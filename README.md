# AI Gesture Control System ✋🤖

## Overview

AI Gesture Control System is a computer vision project built with Python that enables users to control their computer using hand gestures. The system uses a webcam to detect and track hand movements in real time, allowing gesture-based control of volume, scrolling, and navigation without physical contact.

Using MediaPipe for hand tracking and OpenCV for image processing, the project demonstrates how AI and computer vision can create natural and intuitive human-computer interactions.

## Features

* ✋ Real-time hand tracking
* 🔊 Volume control using finger distance
* 📜 Scroll up and down with hand movement
* ➡️⬅️ Swipe gestures for navigation
* 🎥 Live webcam feed with gesture visualization
* 🤖 AI-powered gesture recognition
* ⚡ Real-time computer control

## Technologies Used

* Python
* OpenCV
* MediaPipe
* NumPy
* PyAutoGUI
* Pycaw
* Computer Vision

## Project Structure

```text
├── main.py
├── index.html
└── README.md
```

## How It Works

### Volume Control

The distance between the thumb and index finger is measured to control system volume.

### Swipe Navigation

Horizontal movement of the index finger triggers left and right navigation actions.

### Scrolling

Vertical movement of the index finger controls page scrolling.

### Hand Tracking

MediaPipe detects hand landmarks and provides real-time coordinates for gesture recognition.

## Installation

1. Clone the repository

```bash
git clone https://github.com/your-username/gesture-control-system.git
```

2. Navigate to the project folder

```bash
cd gesture-control-system
```

3. Install dependencies

```bash
pip install
```

## Run the Project

```bash
python main.py
```

## Learning Outcomes

Through this project, I gained experience in:

* Computer Vision
* Hand Gesture Recognition
* Human-Computer Interaction
* Real-Time Image Processing
* Python Automation
* AI-Based Control Systems

## Future Enhancements

* Virtual Mouse Control
* Gesture-Based Presentation Control
* Brightness Control
* Custom Gesture Training
* Multi-Hand Recognition
* Smart Home Device Integration

