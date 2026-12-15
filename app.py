import json
import hashlib
import threading
import time
import subprocess
from datetime import timedelta
from functools import wraps

import cv2
import numpy as np
from flask import (Flask, Response, render_template, request,
                   redirect, url_for, session, abort)

with open("config.json", "r", encoding="utf-8") as f:
    CONFIG = json.load(f)

app = Flask(__name__)
app.secret_key = CONFIG["secret_key"]
app.permanent_session_lifetime = timedelta(days=30)


class CameraStream:
    def __init__(self, cam_cfg):
        self.id = cam_cfg["id"]
        self.name = cam_cfg["name"]
        self.location = cam_cfg.get("location", "")
        self.source = cam_cfg["source"]
        self.frame = None
        self.online = False
        self.lock = threading.Lock()
        self.running = True
        threading.Thread(target=self._run, daemon=True).start()

    def _open(self):
        cap = cv2.VideoCapture(self.source)
        cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
        return cap

    def _run(self):
        cap = None
        fail_count = 0
        while self.running:
            if cap is None or not cap.isOpened():
                self.online = False
                if cap is not None:
                    cap.release()
                cap = self._open()
                if not cap.isOpened():
                    print(f"[{self.id}] connect hocche na, 5 sec por abar try...")
                    time.sleep(5)
                    continue
                print(f"[{self.id}] connected")

            ok, frame = cap.read()
            if not ok or frame is None:
                fail_count += 1
                if fail_count > 30:
                    print(f"[{self.id}] frame lost, reconnecting...")
                    cap.release()
                    cap = None
                    fail_count = 0
                time.sleep(0.1)
                continue

            fail_count = 0
            self.online = True
            ok, buf = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 70])
            if ok:
                with self.lock:
                    self.frame = buf.tobytes()

    def get_frame(self):
        with self.lock:
            return self.frame

    def mjpeg(self):
        while True:
            frame = self.get_frame()
            if frame is None:
                frame = self._placeholder()
                yield (b"--frame\r\nContent-Type: image/jpeg\r\n\r\n" + frame + b"\r\n")
                time.sleep(1)
                continue
            yield (b"--frame\r\nContent-Type: image/jpeg\r\n\r\n" + frame + b"\r\n")
            time.sleep(0.04)

    def _placeholder(self):
        img = np.zeros((360, 640, 3), dtype="uint8")
        cv2.putText(img, "OFFLINE - reconnecting...", (90, 180),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (80, 80, 255), 2)
        _, buf = cv2.imencode(".jpg", img)
        return buf.tobytes()


CAMERAS = {c["id"]: CameraStream(c) for c in CONFIG["cameras"]}


def audio_stream(source):
    cmd = ["ffmpeg", "-loglevel", "error", "-rtsp_transport", "tcp", "-i", source,
           "-vn", "-ac", "1", "-ar", "16000", "-b:a", "48k", "-f", "mp3", "-"]
    kwargs = {}
    if hasattr(subprocess, "CREATE_NO_WINDOW"):
        kwargs["creationflags"] = subprocess.CREATE_NO_WINDOW
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL, **kwargs)
    try:
        while True:
            chunk = proc.stdout.read(4096)
            if not chunk:
                break
            yield chunk
    finally:
        proc.kill()


def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if not session.get("logged_in"):
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return wrapper


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        user = request.form.get("username", "")
        pw_hash = hashlib.sha256(request.form.get("password", "").encode()).hexdigest()
        if user == CONFIG["admin_user"] and pw_hash == CONFIG["admin_password_sha256"]:
            session.permanent = True
            session["logged_in"] = True
            return redirect(url_for("index"))
        error = "Username ba password bhul."
    return render_template("login.html", error=error)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/")
@login_required
def index():
    cams = [{"id": c.id, "name": c.name, "location": c.location,
             "audio": isinstance(c.source, str)}
            for c in CAMERAS.values()]
    return render_template("index.html", cameras=cams)


@app.route("/stream/<cam_id>")
@login_required
def stream(cam_id):
    cam = CAMERAS.get(cam_id)
    if cam is None:
        abort(404)
    return Response(cam.mjpeg(),
                    mimetype="multipart/x-mixed-replace; boundary=frame")


@app.route("/audio/<cam_id>")
@login_required
def audio(cam_id):
    cam = CAMERAS.get(cam_id)
    if cam is None or not isinstance(cam.source, str):
        abort(404)
    return Response(audio_stream(cam.source), mimetype="audio/mpeg",
                    headers={"Cache-Control": "no-store"})


@app.route("/status")
@login_required
def status():
    return {cid: {"online": c.online} for cid, c in CAMERAS.items()}


if __name__ == "__main__":
    app.run(host=CONFIG["host"], port=CONFIG["port"], threaded=True)
