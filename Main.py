import cv2
# Global Variables
drawing = False
ix, iy = -1, -1
image = None
clone = None
def draw_rectangle(event, x, y):
    global ix, iy, drawing, image

    # Mouse Button Pressed
    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        ix, iy = x, y
    
    # Mouse moving (while holding click)
    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            temp = clone.copy()
            cv2.rectangle(temp, (ix, iy), (x, y), (0, 255, 0), 2)
            cv2.imshow("Annotator", temp)
    
    # Mouse button released
    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        cv2.rectangle(image, (ix, iy), (x, y), (0, 255, 0), 2)
        # Add label
        label = "Object"
        cv2.putText(image, label, (ix, iy - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                    (0, 255, 0), 2)
        cv2.imshow("Annotator", image)
# Load image
image = cv2.imread("image.png")
if image is None:
    print("Error: Image not found")
    exit()
clone = image.copy()
# Create window and bind mouse
cv2.namedWindow("Annotator")
cv2.setMouseCallback("Annotator", draw_rectangle)
print("Instructions:")
print("- Click and drag to draw boxes")
print("- Press'r' to reset")
print("- Press'q' to quit")
while True:
    cv2.imshow("Annotator", image)
    key = cv2.waitKey(1) & 0xFF
    if key == ord("r"):
        image = clone.copy()
    elif key == ord("q"):
        break
cv2.destroyAllWindows()
#Save final annotated image
cv2.imwrite ("annotated_output.jpg", image)