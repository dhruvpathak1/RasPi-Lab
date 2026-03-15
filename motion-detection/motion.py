from gpiozero import MotionSensor
from picamera import PiCamera
import time
from time import sleep
import os

# Get the directory of the current script
script_dir = os.path.dirname(os.path.abspath(__file__))

pir = MotionSensor(4)
camera = PiCamera()
camera.rotation = 180

while True:
    pir.wait_for_motion()
    print("Motion detected!")
    camera.start_preview(fullscreen=False, window = (1250,10,640,480))
    
    # To Capture Pictures
    filename = os.path.join(script_dir, (time.strftime("%y%b%d_%H:%M:%S")) + ".jpg")
    camera.capture(filename)
    pir.wait_for_no_motion()
    camera.stop_preview()
    
    # Tp Capture Videos
    # filename = "/home/pi/Desktop/TIP/Motion Detection/" + (time.strftime("%y%b%d_%H:%M:%S")) + ".h264"
    # camera.start_recording(filename)
    # pir.wait_for_no_motion()
    # camera.stop_recording()
    # camera.stop_preview()