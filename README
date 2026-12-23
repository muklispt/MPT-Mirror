# MPT Mirror

<p align="center">
  <strong>Mirror your Android screen. Control your phone. All through USB.</strong>
</p>

<p align="center">
  A Python-based Android screen mirroring desktop application for Windows, powered by PySide6, ADB, and scrcpy.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/GUI-PySide6-green" alt="PySide6">
  <img src="https://img.shields.io/badge/Platform-Windows-blue?logo=windows" alt="Windows">
  <img src="https://img.shields.io/badge/Connection-USB-orange" alt="USB">
  <img src="https://img.shields.io/badge/Status-In%20Development-yellow" alt="In Development">
</p>

---

## Overview

**MPT Mirror** is a Windows desktop application designed to mirror and control Android devices through a USB connection.

The application aims to provide a simple and professional interface for displaying an Android phone's screen on a Windows PC, interacting with the phone using a mouse and keyboard, streaming audio, and recording screen activity.

Built with Python and PySide6, MPT Mirror uses Android Debug Bridge (ADB) for device communication and scrcpy as its screen mirroring engine.

## Features

### Core Features

- **USB Device Detection** – Automatically detect connected Android devices.
- **Real-Time Screen Mirroring** – Display your Android screen on Windows.
- **Mouse Control** – Interact with your phone using a PC mouse.
- **Keyboard Control** – Type and navigate using your PC keyboard.
- **Audio Streaming** – Forward Android audio to your computer.
- **Screen Recording** – Record Android screen activity.
- **Screenshot Capture** – Capture and save phone screen images.

### Additional Features (Planned)

- Resolution configuration.
- FPS and bitrate settings.
- Full-screen mirroring.
- Device connection monitoring.
- Automatic reconnection.
- Customizable application settings.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| PySide6 | Desktop graphical interface |
| ADB | Android device communication |
| scrcpy | Screen mirroring and device control |
| FFmpeg | Optional video processing |
| Git & GitHub | Version control |

## Architecture

```text
MPT Mirror
│
├── Desktop Interface
│   └── PySide6
│
├── Application Services
│   ├── Device Manager
│   ├── ADB Manager
│   ├── Mirror Manager
│   ├── Audio Manager
│   └── Recording Manager
│
└── Android Communication
    ├── ADB
    └── scrcpy
```

## Project Structure

```text
mpt-mirror/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── app/
│   ├── main_window.py
│   │
│   ├── ui/
│   │   ├── dashboard.py
│   │   ├── device_panel.py
│   │   ├── mirror_panel.py
│   │   ├── settings_panel.py
│   │   └── styles.py
│   │
│   ├── services/
│   │   ├── adb_manager.py
│   │   ├── device_manager.py
│   │   ├── mirror_manager.py
│   │   ├── audio_manager.py
│   │   └── recording_manager.py
│   │
│   └── utils/
│       ├── paths.py
│       └── logger.py
│
├── assets/
│   ├── icons/
│   └── images/
│
├── recordings/
├── screenshots/
└── tests/
```

## Requirements

Before installing MPT Mirror, make sure you have:

- Windows 10 or Windows 11.
- Python 3.10 or later.
- An Android smartphone.
- A USB data cable.
- Android Debug Bridge (ADB).
- scrcpy.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/mpt-mirror.git

cd mpt-mirror
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it in PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install scrcpy

Using Windows Package Manager:

```powershell
winget install --exact Genymobile.scrcpy
```

Verify the installation:

```powershell
scrcpy --version
adb version
```

### 5. Enable USB Debugging

1. Open Android Settings.
2. Navigate to About Phone.
3. Tap Build Number seven times to enable Developer Options.
4. Open Developer Options.
5. Enable USB Debugging.
6. Connect your Android phone to your Windows PC.
7. Accept the USB debugging authorization prompt.

### 6. Verify the device connection

```bash
adb devices
```

Your connected Android device should appear in the device list.

### 7. Run the application

```bash
python main.py
```

## Development Roadmap

MPT Mirror is being developed incrementally.

- [x] Python development environment setup.
- [x] ADB and scrcpy installation.
- [x] USB device connection verified.
- [x] Basic Android screen mirroring tested.
- [ ] Build the PySide6 desktop interface.
- [ ] Integrate USB device detection.
- [ ] Implement start and stop mirroring.
- [ ] Implement mouse and keyboard control.
- [ ] Integrate audio streaming.
- [ ] Implement screen recording.
- [ ] Add screenshot functionality.
- [ ] Improve UI and user experience.
- [ ] Add application settings.
- [ ] Package as a Windows executable.

## Screenshots

Application screenshots will be added as the development progresses.

```text
Coming Soon...
```

## Contributing

Contributions, suggestions, and improvements are welcome.

If you would like to contribute:

1. Fork this repository.
2. Create a feature branch.
3. Make your changes.
4. Commit your changes.
5. Push your branch.
6. Open a Pull Request.

## Acknowledgements

MPT Mirror uses the following open-source technologies:

- [scrcpy](https://github.com/Genymobile/scrcpy) – Android screen mirroring.
- [Android Debug Bridge](https://developer.android.com/tools/adb) – Android device communication.
- [PySide6](https://doc.qt.io/qtforpython-6/) – Python bindings for Qt.

## License

This project is intended to be released under the MIT License. See the LICENSE file for details once added.

---

<p align="center">
  <strong>MPT Mirror</strong>
  <br>
  Mirror. Control. Stream.
  <br><br>
  Built with Python ❤️
</p>