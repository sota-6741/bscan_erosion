from pathlib import Path
import cv2

from src.image_utils import InputFile, ImageProcessor

def main():
    file = InputFile(Path("input_images/input_images/Train_265_50cm_187_0to360.png"))

    input_image = cv2.imread(str(file.path))
    gray_image = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)

    masked_image = ImageProcessor.trim(gray_image)

    cv2.imshow(file.path.name, masked_image)
    cv2.waitKey(0)

    cv2.imwrite("output_images/" + file.path.stem + ".png", masked_image)

if __name__ == "__main__":
    main()