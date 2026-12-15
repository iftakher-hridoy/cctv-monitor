cd C:\cctv-app
@'
<h1 align="center">CCTV Monitor</h1>

<p align="center">
  <img src="static/logo.jpg" alt="iFTAKHER_HRiDOY" width="140">
</p>

<p align="center">
  <b>Browser-based live CCTV monitoring web app</b><br>
  Windows-e chole • Multiple IP camera ba USB webcam ekshathe dekha jay
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Flask-Web%20App-black?logo=flask&logoColor=white" alt="Flask">
  <img src="https://img.shields.io/badge/OpenCV-Video-green?logo=opencv&logoColor=white" alt="OpenCV">
  <img src="https://img.shields.io/badge/Platform-Windows-0078D6?logo=windows&logoColor=white" alt="Windows">
  <img src="https://img.shields.io/badge/License-MIT-yellow" alt="License">
</p>

---

## 📸 Demo

<p align="center">
  <img src="static/demo.png" alt="Dashboard demo" width="900">
</p>

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎥 **Multi-camera grid** | 2 / 3 / 4 column layout |
| 🔐 **Login protection** | Password SHA-256 hash diye secure |
| 🔄 **Auto-reconnect** | Camera disconnect hole nijei abar connect kore |
| 📷 **Screenshot** | PNG, camera name ar time sho |
| ⏺️ **Recording** | MP4 (browser support na korle WebM) |
| 🪟 **Picture-in-Picture** | Ekta camera alada window-te dekha |
| 🔊 **Sound on/off** | Camera-r audio manually on/off |
| ⏻ **Power on/off** | Prottek camera alada kore band/chalu |
| 🕒 **Live clock** | Header-e current time |

---

## 🧰 Requirements

- Windows 10 / 11
- Python 3.9+
- ffmpeg (sound feature-er jonno)

---

## ⚙️ Setup

**1. Packages install koro**

```bash
pip install flask opencv-python numpy
```

**2. Config banao**

```bash
copy config.example.json config.json
```

`config.json` e tomar camera RTSP URL, admin username, ar password-er SHA-256 hash boshao.

**3. Password hash banao**

```bash
python -c "import hashlib; print(hashlib.sha256('your_password'.encode()).hexdigest())"
```

**4. Chalao**

```bash
python app.py
```

Browser e khulo: **http://localhost:5000**

---

## 📁 Project structure




---

## 👨‍💻 Author

**iFTAKHER_HRiDOY**
Network Engineer • [Blog](http://iftakherhridoy.blogspot.com/)

<p align="center">
  <sub>Powered by <a href="http://iftakherhridoy.blogspot.com/">iFTAKHER_HRiDOY</a></sub>
</p>
'@ | Set-Content README.md -Encoding utf8
