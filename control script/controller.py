import cv2

cam = cv2.VideoCapture(0)

while True:

    ret, frame = cam.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)
    cv2.imshow("My cam", frame)


    if cv2.waitKey(1) & 0XFF == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()