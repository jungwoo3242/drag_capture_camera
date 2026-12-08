import numpy as np
import cv2

drawing = False
x0 = -1
y0 = -1
cur = None
box = None

capture_flag = False
count = 0

def onMouse(event, x, y, flag, params) : 
    global drawing
    global x0
    global y0
    global cur
    global box
    global capture_flag

    if event == cv2.EVENT_LBUTTONDOWN : 
        drawing = True
        x0, y0 = x, y
        cur = (x, y)

    elif event == cv2.EVENT_MOUSEMOVE and drawing : 
        cur = (x, y)

    elif event == cv2.EVENT_LBUTTONUP : 
        drawing = False

        leftTop_x = min(x0, x)
        leftTop_y = min(y0, y)
        rightBottom_x = max(x0, x)
        rightBottom_y = max(y0, y)

        box = (leftTop_x, leftTop_y, rightBottom_x, rightBottom_y)
        print(box)

        capture_flag = True

cap = cv2.VideoCapture(1)
if cap.isOpened() :
    cv2.namedWindow('camera')
    cv2.setMouseCallback('camera', onMouse)

    while True : 
        ret, frame = cap.read()
        
        if ret :

            clean = frame.copy()

            if drawing and cur is not None : 
                cv2.rectangle(frame, (x0, y0), cur, (0,255,255), 5)

            elif box is not None : 
                cv2.rectangle(frame, (box[0], box[1]), (box[2], box[3]), (0,255,0), 5)

            if capture_flag and box is not None : 
                x1, y1, x2, y2 = box
                if x2 - x1 > 20 and y2 - y1 > 10 : 
                    crop = clean[y1:y2, x1:x2]
                    cv2.imshow('capture', crop)
                    cv2.imwrite(f'capture_{count}.png', crop)
                    print('capture : ', count)
                    count += 1
                capture_flag = False
                box = None

            cv2.imshow('camera', frame)

            key = cv2.waitKey(1) & 0xFF
            if key == 27 : 
                break
            if key == ord('r') : 
                box = None

        else : 
            print('can not read frame!')
            break

else : 
    print('can not find camera!')
cap.release()
cv2.destroyAllWindows()        