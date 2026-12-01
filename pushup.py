import cv2
import mediapipe as mp
import numpy as np
import yt_dlp
import vlc
import time

YOUTUBE_URL = "https://www.youtube.com/watch?v=kxvUi7MBLf8"

ydl_opts = {"format": "best"}
with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(YOUTUBE_URL, download=False)
    video_url = info["url"]

# play audio
player = vlc.MediaPlayer(video_url)
player.play()

time.sleep(2)

video = cv2.VideoCapture(video_url)
cap = cv2.VideoCapture(0)

mp_pose = mp.solutions.pose

def calculate_angle(a,b,c):
    a=np.array(a); b=np.array(b); c=np.array(c)
    radians=np.arctan2(c[1]-b[1],c[0]-b[0]) - np.arctan2(a[1]-b[1],a[0]-b[0])
    angle=np.abs(radians*180.0/np.pi)
    if angle>180: angle=360-angle
    return angle

counter = 0
stage = None

with mp_pose.Pose() as pose:
    while True:

        ret, frame = cap.read()
        ret2, vid = video.read()

        if not ret2:
            video.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue

        vid = cv2.resize(vid, (1280,720))

        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = pose.process(image)
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        try:
            lm = results.pose_landmarks.landmark

            shoulder=[lm[mp_pose.PoseLandmark.LEFT_SHOULDER.value].x,
                      lm[mp_pose.PoseLandmark.LEFT_SHOULDER.value].y]
            elbow=[lm[mp_pose.PoseLandmark.LEFT_ELBOW.value].x,
                   lm[mp_pose.PoseLandmark.LEFT_ELBOW.value].y]
            wrist=[lm[mp_pose.PoseLandmark.LEFT_WRIST.value].x,
                   lm[mp_pose.PoseLandmark.LEFT_WRIST.value].y]

            angle = calculate_angle(shoulder, elbow, wrist)

            if angle > 160:
                stage="up"
            if angle < 90 and stage=="up":
                stage="down"
                counter+=1
        except:
            pass

        cam_small = cv2.resize(image,(320,240))
        vid[20:260,20:340] = cam_small

        cv2.putText(vid,f'Pushups: {counter}',
                    (30,300),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,(0,0,255),3)

        cv2.imshow("Pushup Motivation", vid)

        if cv2.waitKey(10) & 0xFF == ord('q'):
            break

cap.release()
video.release()
player.stop()
cv2.destroyAllWindows()