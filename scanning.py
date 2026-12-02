import cv2

def scan_crop(image_path):
    image = cv2.imread(image_path)

    if image is None:
        print("Image Not Found")
        return None

    image = cv2.resize(image, (256, 256))
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    print("Image Scanning Completed")
    return image


if __name__ == "__main__":
    result = scan_crop("test.jpg")

    if result is not None:
        print("Image Ready For Detection")