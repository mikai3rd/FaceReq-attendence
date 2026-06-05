"""
Register a new face from your webcam.
Run:  python register_face.py
"""
 
import cv2
import os
 
KNOWN_FACES_DIR = "known_faces"
 
def main() -> None:
    """
    Entry point for the face registration utility.
 
    Prompts the user to enter a name, opens the default webcam, and displays
    a live preview. When the user presses SPACE, the current frame is saved
    as a JPEG to the known_faces/ directory under the given name
    (e.g. "john_doe" → known_faces/john_doe.jpg). Press Q to cancel
    without saving.
 
    The saved image is later used by attendance.py to encode and recognise
    that person during live video processing.
 
    Returns:
        None
    """
    name = input("Enter person's name (e.g. john_doe): ").strip()
    if not name:
        print("Name cannot be empty.")
        return
 
    os.makedirs(KNOWN_FACES_DIR, exist_ok=True)
 
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("[ERROR] Could not open webcam.")
        return
 
    print("\nLook at the camera and press  SPACE  to capture, or  Q  to cancel.\n")
 
    while True:
        ret, frame = cap.read()
        if not ret:
            break
 
        cv2.putText(
            frame,
            "SPACE = capture   Q = quit",
            (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 220, 0), 2
        )
        cv2.imshow("Register Face", frame)
 
        key = cv2.waitKey(1) & 0xFF
        if key == ord(" "):
            path = os.path.join(KNOWN_FACES_DIR, f"{name}.jpg")
            cv2.imwrite(path, frame)
            print(f"[SAVED] {path}")
            break
        elif key == ord("q"):
            print("Cancelled.")
            break
 
    cap.release()
    cv2.destroyAllWindows()
 
if __name__ == "__main__":
    main()