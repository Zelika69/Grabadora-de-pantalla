import pyautogui
import cv2
import numpy as np
import datetime

def record_screen():
    # Get screen size
    screen_width, screen_height = pyautogui.size()

    # Define the codec and create VideoWriter object
    fourcc = cv2.VideoWriter_fourcc(*"XVID")
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    output_filename = f"screen_recording_{timestamp}.avi"
    out = cv2.VideoWriter(output_filename, fourcc, 20.0, (screen_width, screen_height))

    print(f"Recording started. Output file: {output_filename}")
    print("Press 'Ctrl + C' to stop recording.")

    try:
        while True:
            # Take a screenshot
            img = pyautogui.screenshot()

            # Convert the screenshot to a numpy array
            frame = np.array(img)

            # Convert RGB to BGR (OpenCV uses BGR format)
            frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

            # Write the frame
            out.write(frame)

            # Optional: Display the recording screen (can be commented out)
            cv2.imshow('Recording', frame)

            # Stop recording if 'q' is pressed (optional)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except KeyboardInterrupt:
        print("\nRecording stopped.")

    finally:
        # Release everything if job is finished
        out.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    record_screen()