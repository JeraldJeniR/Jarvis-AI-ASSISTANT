import cv2
import os

import cv2

def open_camera():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        return "Unable to access camera"

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        cv2.imshow("Jarvis Camera", frame)

        # press Q to close camera
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    return "Camera closed"

import webbrowser

def play_song(song):
    url = f"https://www.youtube.com/results?search_query={song}"
    webbrowser.open(url)
    return f"Playing {song}"


def play_music(folder):

    songs = os.listdir(folder)

    if songs:
        os.startfile(os.path.join(folder, songs[0]))