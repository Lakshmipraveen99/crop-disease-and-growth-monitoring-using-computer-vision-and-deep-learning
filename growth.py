import cv2
import numpy as np


def calculate_growth(image_path):
    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Image Not Found")

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    lower = np.array([35, 40, 40])
    upper = np.array([85, 255, 255])

    mask = cv2.inRange(hsv, lower, upper)

    green_area = cv2.countNonZero(mask)
    total_area = image.shape[0] * image.shape[1]

    percentage = (green_area / total_area) * 100

    return percentage


def compare_growth(day1_image, day2_image):
    day1 = calculate_growth(day1_image)
    day2 = calculate_growth(day2_image)

    difference = day2 - day1

    print("First Observation:", round(day1, 2), "%")
    print("Second Observation:", round(day2, 2), "%")
    print("Green Area Change:", round(difference, 2), "%")

    return difference