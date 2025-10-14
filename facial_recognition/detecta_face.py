# facial_recognition/detecta_face.py
import cv2
import os
import numpy as np
import argparse
from pathlib import Path
import time
from integration.send_to_api import enviar_evento

BASE_DIR = Path(__file__).resolve().parent
DATASET_DIR = BASE_DIR / "dataset"
MODEL_DIR = BASE_DIR / "model"
MODEL_FILE = MODEL_DIR / "model.yml"
CASCADE_PATH = BASE_DIR / "haarcascade_frontalface_default.xml"

# Cria pastas
DATASET_DIR.mkdir(exist_ok=True)
MODEL_DIR.mkdir(exist_ok=True)

def get_face_detector():
    if not CASCADE_PATH.exists():
        raise FileNotFoundError(f"Haar cascade não encontrado em: {CASCADE_PATH}")
    return cv2.CascadeClassifier(str(CASCADE_PATH))

def collect_faces(name, cam_index=0, max_samples=40):
    """Captura rostos e salva em dataset/<name>/"""
    person_dir = DATASET_DIR / name
    person_dir.mkdir(parents=True, exist_ok=True)
    cap = cv2.VideoCapture(cam_index)
    detector = get_face_detector()
    count = len(list(person_dir.glob("*.jpg")))
    print(f"[collect] Capturando para {name} — já há {count} imagens.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[collect] Erro na câmera.")
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = detector.detectMultiScale(gray, 1.2, 5, minSize=(80,80))
        for (x,y,w,h) in faces:
            cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 2)
            cv2.putText(frame, f"Imgs: {count}", (x,y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

        cv2.imshow("Registrar rosto — 's' salva | 'q' sai", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('s') and len(faces) > 0:
            x,y,w,h = faces[0]
            face = gray[y:y+h, x:x+w]
            face = cv2.resize(face, (200,200))
            filename = person_dir / f"{int(time.time())}_{count}.jpg"
            cv2.imwrite(str(filename), face)
            print(f"[collect] Salvo {filename}")
            count += 1
            if count >= max_samples:
                break
        elif key == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

def prepare_training_data():
    faces, labels, label_map = [], [], {}
    label_id = 0
    for folder in sorted(DATASET_DIR.iterdir()):
        if not folder.is_dir(): continue
        label_map[label_id] = folder.name
        for img_file in folder.glob("*.jpg"):
            img = cv2.imread(str(img_file), cv2.IMREAD_GRAYSCALE)
            if img is not None:
                faces.append(img)
                labels.append(label_id)
        label_id += 1
    return faces, labels, label_map

def train_model():
    faces, labels, label_map = prepare_training_data()
    print(f"[train] {len(faces)} imagens | {len(label_map)} pessoas")
    model = cv2.face.LBPHFaceRecognizer_create()
    model.train(faces, np.array(labels))
    MODEL_DIR.mkdir(exist_ok=True)
    model.write(str(MODEL_FILE))
    np.save(MODEL_DIR / "label_map.npy", label_map)
    print(f"[train] Modelo salvo em {MODEL_FILE}")

def load_model():
    if not MODEL_FILE.exists():
        print("[load] Nenhum modelo encontrado. Rode --train.")
        return None, None
    model = cv2.face.LBPHFaceRecognizer_create()
    model.read(str(MODEL_FILE))
    label_map = np.load(MODEL_DIR / "label_map.npy", allow_pickle=True).item()
    return model, label_map

def recognize_loop(cam_index=0, min_confidence=60):
    cap = cv2.VideoCapture(cam_index)
    detector = get_face_detector()
    model, label_map = load_model()
    if model is None: return

    print("[recognize] Iniciando... 'q' para sair")
    while True:
        ret, frame = cap.read()
        if not ret: break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = detector.detectMultiScale(gray, 1.2, 5, minSize=(80,80))
        for (x,y,w,h) in faces:
            face = cv2.resize(gray[y:y+h, x:x+w], (200,200))
            label, confidence = model.predict(face)
            name = label_map.get(label, "Desconhecido")
            color = (0,255,0) if confidence <= min_confidence else (0,0,255)
            cv2.rectangle(frame, (x,y), (x+w, y+h), color, 2)
            cv2.putText(frame, f"{name} ({confidence:.1f})", (x,y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

            if confidence <= min_confidence:
                enviar_evento(name, confidence)
                time.sleep(1)

        cv2.imshow("Reconhecimento Facial", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["collect","train","recognize"], default="recognize")
    parser.add_argument("--name", type=str)
    parser.add_argument("--cam", type=int, default=0)
    parser.add_argument("--max", type=int, default=40)
    return parser.parse_args()

if __name__ == "__main__":
    args = parse_args()
    if args.mode == "collect":
        if not args.name:
            print("Use --name para registrar o rosto.")
        else:
            collect_faces(args.name, args.cam, args.max)
    elif args.mode == "train":
        train_model()
    elif args.mode == "recognize":
        recognize_loop(args.cam)
