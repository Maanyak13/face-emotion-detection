import cv2
import numpy as np
from tensorflow.keras.models import load_model

model = load_model("emotion_model.h5")

face_classifier = cv2.CascadeClassifier(
    'haarcascade_frontalface_default.xml'
)

emotion_labels = [
    'Angry','Disgust','Fear',
    'Happy','Sad','Surprise','Neutral'
]

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_classifier.detectMultiScale(gray,1.3,5)

    for (x,y,w,h) in faces:

        roi_gray = gray[y:y+h, x:x+w]

        roi_gray = cv2.resize(roi_gray,(48,48))

        roi = roi_gray/255.0
        roi = np.reshape(roi,(1,48,48,1))

        prediction = model.predict(roi)

        label = emotion_labels[np.argmax(prediction)]

        cv2.putText(frame,label,(x,y),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,(0,255,0),2)

        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)

    cv2.imshow("Emotion Detector",frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()