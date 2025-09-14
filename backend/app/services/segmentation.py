import cv2
import os

def segment(image_path, doc_id):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    pieces_dir = f"storage/fragments/{doc_id}/pieces"
    os.makedirs(pieces_dir, exist_ok=True)
    pieces = []

    for i, cnt in enumerate(contours):
        x,y,w,h = cv2.boundingRect(cnt)
        piece = img[y:y+h, x:x+w]
        piece_path = f"{pieces_dir}/piece_{i}.png"
        cv2.imwrite(piece_path, piece)
        pieces.append(piece_path)

    return pieces
