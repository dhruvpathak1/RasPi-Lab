



### **Project Description**

This repository is a collection of mini-projects built on the **Raspberry Pi 3 Model B+**, showcasing fundamental concepts in embedded systems and physical computing. Each project demonstrates practical applications of hardware-software integration, including sensor interfacing, GUI development, and computer vision. The projects serve as a hands-on portfolio of work with the Raspberry Pi platform, using **Python** as the primary programming language.



### **Hardware & Components**

The following components were used across the projects:

* Raspberry Pi 3 B+
* Camera (5MP)
* PIR Motion Sensor
* MPU6050 (3-axis accelerometer and gyroscope)
* LEDs (Red, Green, White)
* Resistors (1K Ohm, 300 Ohm)
* Breadboard and Jumper Wires
* Standard peripherals: HDMI Cord, Micro USB, Keyboard, Mouse, Display Screen
* Multi-meter



### **Mini-Projects**

#### **1. Control Lights**
This project demonstrates basic GPIO control using a Python-based GUI. It utilizes the **Tkinter library** to create an interface that allows users to switch two LEDs (red and green) on or off, make them blink, or fade them in and out.

#### **2. Motion Detection System**
This project captures images when motion is detected using a **PIR motion sensor** and a connected camera module. The system leverages the PIR sensor's ability to detect differential changes in infrared (IR) light to trigger the camera, effectively acting as a simple security system.

#### **3. Face Detection**
This project focuses on basic computer vision. It uses a camera module to capture an image and then applies the **Haar Cascade methodology**, specifically the `haarcascade_frontalface_default.xml` classifier, to detect and count the number of faces within the frame.

#### **4. Coordinate System**
This project uses an **MPU6050 sensor** to measure key physical parameters. The MPU6050's built-in accelerometer and gyroscope are used to calculate an object's acceleration, velocity, direction, and displacement. The sensor also provides ambient temperature readings.



### **Further Information**

A detailed report, including circuit diagrams, code explanations, and project results, can be found in the `RASPBERRY_PI_MINI_PROJECT_REPORT` file within this repository.
