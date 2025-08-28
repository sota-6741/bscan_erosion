import os
from dataclasses import dataclass
from typing import ClassVar

from pathlib import Path
import matplotlib.pyplot as plt
import cv2
import numpy as np

@dataclass(frozen=True)
class InputFile():
    path: Path
    BASE_DIRECTORY: ClassVar[Path]= Path("input_images/").resolve()
    ALLOWED_EXTENSIONS: ClassVar[list[str]] = [".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"]

    def __post_init__(self):
        #Pathオブジェクトに変換
        object.__setattr__(self, "path", Path(self.path).resolve())

        if not self.path.exists():
            raise FileNotFoundError(f"File not found: {self.path}")
        
        if not self.path.is_file(): 
            raise NotADirectoryError(f"Not a directory: {self.path}")

        if os.path.commonpath([self.BASE_DIRECTORY, self.path.resolve()]) != str(self.BASE_DIRECTORY):
            raise ValueError(f"File is outside of base directory:  {self.BASE_DIRECTORY}")

        if self.path.suffix.lower() not in self.ALLOWED_EXTENSIONS:
            raise ValueError(f"Unsupported file extension: {self.path.suffix}")

class ImageProcessor():
    @staticmethod
    def trim(image):
        # 輪郭の抽出
        contours, _ = cv2.findContours(
            image, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
        )

        # 面積が最大の輪郭を選択する
        max_contour = max(contours, key=lambda contour: cv2.contourArea(contour))

        # 元画像と同じサイズのマスクを作成
        mask = np.zeros(image.shape[:2], dtype=np.uint8)

        # 最大輪郭を白で塗りつぶす
        cv2.drawContours(mask, [max_contour], -1, color=255, thickness=-1)

        # 元画像にマスクを適用
        masked_image = cv2.bitwise_and(image, image, mask=mask)

        # バウンディングボックスでトリミング
        x, y, w, h = cv2.boundingRect(max_contour)
        cropped_image = masked_image[y:y+h, x:x+w]

        return cropped_image

    def erosion(image):
        

