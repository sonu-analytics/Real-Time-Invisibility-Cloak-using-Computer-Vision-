import cv2
import numpy as np
import time

# Initialize webcam
cap = cv2.VideoCapture(0)

# Wait for camera to warm up
time.sleep(3)

# Capture background for 60 frames to stabilize
background = None
for i in range(60):
    ret, background = cap.read()
background = cv2.flip(background, 1)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.flip(frame, 1)

    # Convert to HSV color space
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Adjusted red color range for maximum coverage
    lower_red1 = np.array([0, 70, 20])  # Wider range
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([170, 70, 20])  # Wider range
    upper_red2 = np.array([180, 255, 255])

    # Adjusted orange color range
    lower_orange = np.array([10, 20, 20])  # Wider range
    upper_orange = np.array([25, 255, 255])

    # Create masks for red and orange
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    mask3 = cv2.inRange(hsv, lower_orange, upper_orange)
    mask = mask1 + mask2 + mask3

    # Refine mask: Minimal erode, then strong dilate for full coverage
    kernel = np.ones((4, 4), np.uint8)  # Increased kernel size for better edge coverage
    mask = cv2.erode(mask, kernel, iterations=15)  # Minimal erosion
    mask = cv2.dilate(mask, kernel, iterations=60)  # Increased dilation for lower part

    # Invert mask
    mask_inv = cv2.bitwise_not(mask)

    # Extract background and current frame parts
    res1 = cv2.bitwise_and(background, background, mask=mask)
    res2 = cv2.bitwise_and(frame, frame, mask=mask_inv)

    # Combine for invisibility effect
    final_output = cv2.addWeighted(res1, 1, res2, 1, 0.0)

    # Display result
    cv2.imshow("Invisibility Cloak", final_output)

    # Exit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()