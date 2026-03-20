import cv2
from djitellopy import tello
from ultralytics import YOLO
import datetime
import os

os.makedirs("./drone_photos", exist_ok=True)

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)
model = YOLO("yolov8n.pt")

class CV2Parser:
    def detect_objects(self, img):
        results = model(img)
        detected_objects = []
        for r in results:
            for b in r.boxes:
                class_id = int(b.cls[0])
                conf = b.conf[0].item()
                if conf > 0.7:
                    label = model.names[class_id]
                    detected_objects.append(label)
                    x1, y1, x2, y2 = map(int, b.xyxy[0])
                    cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    cv2.putText(img, label, (x1, y1 - 10),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        return img, detected_objects

    def detect_faces(self, img):
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        for (x, y, w, h) in faces:
            cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
        return img, faces

    def save_photo(self, orig_img):
        ct = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")  # ✅ Windows-safe
        filename = f"./drone_photos/tello_{ct}.jpg"

        ok = cv2.imwrite(filename, orig_img)
        print("Saving:", filename, "OK" if ok else "FAILED")

# connect to tello
mytel = tello.Tello()
mytel.connect()
print("Battery:", mytel.get_battery())

cv2_parser = CV2Parser()
mytel.streamon()
saved_recently = 0  # simple cooldown counter

while True:
    orig_img = mytel.get_frame_read().frame
    orig_img = cv2.resize(orig_img, (360, 240))

    frame, detected_objects = cv2_parser.detect_objects(orig_img.copy())
    cv2.imshow("AI Vision", frame)

    if 'person' in detected_objects:
        face_img, faces = cv2_parser.detect_faces(orig_img.copy())
        cv2.imshow("AI Vision", face_img)
        print("faces=", faces)

        # ✅ save ONLY if a face is detected
        if len(faces) > 0 and saved_recently == 0:
            print("faces:", faces)
            cv2_parser.save_photo(orig_img)
            saved_recently = 20  # cooldown ~20 frames so it doesn’t spam saves


    if saved_recently > 0:
        saved_recently -= 1

    # add movement control
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
