import cv2
import numpy as np
import os

def assemble(pieces, doc_id):
    # Simplified: place pieces horizontally
    imgs = [cv2.imread(p) for p in pieces]
    assembled = cv2.hconcat(imgs)

    out_dir = f"storage/reconstructed/{doc_id}"
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}/page_0_canvas.png"
    cv2.imwrite(out_path, assembled)

    return out_path
