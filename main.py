from scanning import scan_crop
from detection import detect_disease
from growth import calculate_growth
from database import save_disease, save_growth


def run_project(image_path, vegetable_name):

    image = scan_crop(image_path)

    if image is None:
        return

    disease, confidence = detect_disease(image_path)

    growth = calculate_growth(image_path)

    save_disease(
        vegetable_name,
        disease,
        float(confidence),
        image_path
    )

    save_growth(
        vegetable_name,
        float(growth)
    )

    print("\n========== PROJECT RESULTS ==========")
    print("Vegetable:", vegetable_name)
    print("Disease:", disease)
    print("Confidence:", round(float(confidence), 2), "%")
    print("Green Area:", round(growth, 2), "%")
    print("=====================================")


if __name__ == "__main__":
    run_project("test.jpg", "Tomato")