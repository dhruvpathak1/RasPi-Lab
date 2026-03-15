# Raspberry Pi Mini Projects Portfolio

This repository showcases a series of mini-projects developed on the **Raspberry Pi 3 Model B+**. These projects demonstrate various aspects of embedded systems, hardware-software integration, and computer vision using Python.

![Raspberry Pi Interface](assets/images/2.jpg)

## 📋 Table of Contents
- [Project Overview](#project-overview)
- [Hardware Components](#hardware-components)
- [Software Requirements](#software-requirements)
- [Repository Structure](#repository-structure)
- [Project Modules](#project-modules)
  - [1. LED Control Panel](#1-led-control-panel)
  - [2. Motion Detection System](#2-motion-detection-system)
  - [3. Face Detection](#3-face-detection)
  - [4. Gyroscope & Coordinate System](#4-gyroscope--coordinate-system)
- [Documentation](#documentation)

---

## 🚀 Project Overview
The goal of this portfolio is to explore the capabilities of the Raspberry Pi platform through practical applications. The following flowchart outlines the general development process followed for these projects:

![Development Flowchart](assets/images/0.png)

### Key Areas of Exploration:
- **GPIO Manipulation:** Controlling LEDs and reading sensor data.
- **GUI Development:** Building user interfaces with Tkinter.
- **Computer Vision:** Implementing real-time face detection with OpenCV.
- **Sensor Interfacing:** Using I2C for accelerometer and gyroscope data.

---

## 🛠 Hardware Components
The following hardware was used across the various projects:
- **Core:** Raspberry Pi 3 Model B+
- **Camera:** 5MP Raspberry Pi Camera Module
- **Sensors:**
  - PIR Motion Sensor
  - MPU6050 (3-axis Accelerometer & Gyroscope)
- **Output:** LEDs (Red, Green, White)
- **Other:** Resistors (1KΩ, 300Ω), Breadboard, Jumper Wires, Multimeter.

---

## 💻 Software Requirements
The projects are written in **Python 3**. The following libraries are required:

```bash
# Update system
sudo apt-get update

# Install dependencies
pip install opencv-python numpy gpiozero RPi.GPIO mpu6050-raspberrypi
```
*Note: `picamera` and `tkinter` are typically pre-installed on Raspberry Pi OS.*

---

## 📁 Repository Structure
The repository is organized into functional modules for ease of navigation:

```text
.
├── assets/             # Project images and diagrams
├── docs/               # Technical reports and presentations
├── face-detection/     # OpenCV face detection module
├── gyroscope/          # MPU6050 sensor interfacing
├── led-control/        # LED GPIO and GUI control
└── motion-detection/   # PIR sensor and camera integration
```

---

## 🔧 Project Modules

### 1. LED Control Panel
Located in `led-control/`.
- `ledcontrols.py`: A Tkinter-based GUI to turn LEDs on/off or blink them.
- `ledfade.py`: Demonstrates Pulse Width Modulation (PWM) to fade LEDs in and out.

**How to run:**
```bash
python3 led-control/ledcontrols.py
```

### 2. Motion Detection System
Located in `motion-detection/`.
Uses a PIR sensor to trigger the camera. When motion is detected, the system captures a timestamped image.

**How to run:**
```bash
python3 motion-detection/motion.py
```

### 3. Face Detection
Located in `face-detection/`.
Utilizes OpenCV and Haar Cascade classifiers to detect faces in an image captured by the Pi Camera.

**How to run:**
```bash
python3 face-detection/face_detection.py
```

### 4. Gyroscope & Coordinate System
Located in `gyroscope/`.
Interfaces with the MPU6050 sensor via I2C to provide real-time acceleration, rotation (gyroscope), and temperature data.

**How to run:**
```bash
python3 gyroscope/gyroscope.py
```

---

## 📄 Documentation
For detailed technical info, circuit diagrams, and final reports, please refer to the `docs/` folder:
- [Final Report](docs/final-report.pdf)
- [Mini Project Report](docs/mini-project-report.pdf)
- [Executive Summary](docs/executive-summary.pdf)
- [Final Presentation](docs/final-presentation.pdf)

---
*Developed by Dhruv Pathak*
