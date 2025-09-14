import cv2
import os

def restore(image_path, doc_id):
    img = cv2.imread(image_path)
    mask = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    restored = cv2.inpaint(img, mask, 3, cv2.INPAINT_TELEA)

    out_path = f"storage/reconstructed/{doc_id}/page_0_final.png"
    cv2.imwrite(out_path, restored)
    return out_path
