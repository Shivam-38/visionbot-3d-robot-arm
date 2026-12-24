"""Veidio capturing in Real time."""

# import cv2

# cam = cv2.VideoCapture(0)

# width = int(cam.get(cv2.CAP_PROP_FRAME_WIDTH))
# height = int(cam.get(cv2.CAP_PROP_FRAME_HEIGHT))

# print(width, height)

# cam.release()

"""Properties of a camera
CAP_PROP_FRAME_WIDTH
CAP_PROP_FRAME_HEIGHT
CAP_PROP_FPS
CAP_PROP_BRIGHTNESS
CAP_PROP_CONTRAST"""

# fps = int(cam.get(cv2.CAP_PROP_FPS))
# print(fps)
# cam.release()


"""Change webcam resolution"""

# cam.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
# cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

# width = int(cam.get(cv2.CAP_PROP_FRAME_WIDTH))
# height = int(cam.get(cv2.CAP_PROP_FRAME_HEIGHT))

# print(width,height)
# cam.release()

"""here cam.set() request camera setting"""

"""Process every webcam frame now"""

# while True:

#     ret, frame = cam.read()

#     if not ret:
#         break

#     # flip the webcam frame horizontal
#     frame = cv2.flip(frame, 1) 

#     # convert frame into grayscale

#     gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

#     # display frame
#     cv2.imshow("Origin Video", frame)
#     cv2.imshow("Grayscale video", gray)

#     if cv2.waitKey(1) & 0XFF == ord("q"):
#         break

# cam.release()
# cv2.destroyAllWindows()

"""Calculate FPS using time module"""

import cv2
import time

cam = cv2.VideoCapture(0)

while True:

    start = time.time()

    ret, frame = cam.read()

    if not ret:
        break

    frame = cv2.flip(frame,1)

    end = time.time()

    fps = 1/ (end - start)

    cv2.putText(
        frame,
        f"FPS: {int(fps)}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255, 0),
        2
    )

    
    
    cv2.imshow("FPS counter", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()