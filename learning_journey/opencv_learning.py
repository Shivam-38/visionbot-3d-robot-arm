"""Veidio capturing in Real time."""

import cv2

cam = cv2.VideoCapture(0)

width = int(cam.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cam.get(cv2.CAP_PROP_FRAME_HEIGHT))

print(width, height)

cam.release()

"""Properties of a camera
CAP_PROP_FRAME_WIDTH
CAP_PROP_FRAME_HEIGHT
CAP_PROP_FPS
CAP_PROP_BRIGHTNESS
CAP_PROP_CONTRAST"""

fps = int(cam.get(cv2.CAP_PROP_FPS))
print(fps)
cam.release()
