"""Here we can understand how to capture a video using opencv, 
capturing a video is like capturing many pictures or frame per second."""

"""importing the opencv library by import cv2"""
import cv2


"""After importing library we needs to open our webcam, so we need VideoCapture() image object to open our webcam,
here we need to pass an argument into this object where the argument must be the image capturing source or a video file like: video.mp4,
every argument in these paranthesise is a webcam 0 is our default webcam and if we have other webcam so we pass 1 or so on."""
cam = cv2.VideoCapture(0)


"""Now we are able to open our webcam so now lets set the frames so we just set our frame as our window default frame,
cam.get() helps us to set frames, int convert our return into integer."""
width = int(cam.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cam.get(cv2.CAP_PROP_FRAME_HEIGHT))



while True:

    ret,frame = cam.read()
    # print(ret)
    # print(frame)

    if not ret:
        break

    cv2.imshow("My webcam", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()

