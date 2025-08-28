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

