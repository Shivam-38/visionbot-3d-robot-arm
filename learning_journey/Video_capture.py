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



"""Now we only capture the one image at a time so let create a loop having 30 or 60 frames per second where we use while loop,
so the images continuesly appears on the screen and it feels like a video suppose we there is 30 FPS which means 30 frames per second,
imagine is if we want 10 sec video so we need 300 frames for 10 sec video  how intresting it is, so we use while loop having Ture statement."""

while True:

    """cam.read() is the most important for continues frame appearance here, it looks at two things 1 is "ret" which is the frame was successfully  
    captured  or not and the 2nd one is "frame" means the actual image captured by the camera   """
    ret,frame = cam.read()

    """here ret give true and frame prints a 3d arrays in the form of tuple"""
    # print(ret)
    # print(frame)
    # print(type(frame))
    # print(frame.shape)
    # print(frame.size)

    """if ret is false the it break the code block """
    if not ret:
        break

    """now imshow() helps to display our frame and window is takes two arguments one is window name and other is frame"""
    cv2.imshow("My webcam", frame)

    """this helps us to take exit form that window using some keys, herre waitkey() is the time taken in millisecond to exit
    after the key pressed """
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
"""release() close the webcam connection and destroyALLWindows() closes opencv windows"""
cam.release()
cv2.destroyAllWindows()

