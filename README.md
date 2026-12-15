# CCTV Monitor

<p align="center">
  <img src="static/logo.jpg" alt="iFTAKHER_HRiDOY" width="160">
</p>

Browser-based live CCTV monitoring web app, Windows-e chole. Multiple IP camera ba USB webcam ekshathe dekha jay.

## Features

- Multi-camera live grid (2 / 3 / 4 column)
- Login protection (password SHA-256 hash)
- Auto-reconnect jodi camera disconnect hoy
- Screenshot (PNG) with camera name and time
- Video recording (MP4, browser support na korle WebM)
- Picture-in-Picture
- Per-camera sound on/off (RTSP audio)
- Per-camera power on/off
- Live clock, Logout

## Requirements

- Windows 10/11
- Python 3.9+
- ffmpeg (sound feature-er jonno)

## Setup

```bash
pip install flask opencv-python numpy
copy config.example.json config.json
```

`config.json` e tomar camera RTSP URL, admin username, ar password-er SHA-256 hash boshao.

Hash banate:

```bash
python -c "import hashlib; print(hashlib.sha256('your_password'.encode()).hexdigest())"
```

Run:

```bash
python app.py
```

Browser e khulo: `http://localhost:5000`

## Project structure

---

Powered by [iFTAKHER_HRiDOY](http://iftakherhridoy.blogspot.com/)
