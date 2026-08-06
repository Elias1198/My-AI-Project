import sys
import os
import requests
from ultralytics import YOLO

MODEL_PATH = "food_model.onnx"  # Or "food.engine" if converted to TensorRT
USDA_API_KEY = "Bgw4tspONl56Sfs1O1nFQso1avpxA5s9xHhfd0m7"

def get_basic_nutrition(food_name):
    """Fetches calories for a detected food item from USDA API."""
    url = f"https://api.nal.usda.gov/fdc/v1/foods/search?query={food_name}&pageSize=1&api_key={USDA_API_KEY}"
    try:
        response = requests.get(url, timeout=5).json()
        if "foods" in response and len(response["foods"]) > 0:
            food_data = response["foods"][0]
            nutrients = food_data.get("foodNutrients", [])
            
            # Find energy (calories)
            for n in nutrients:
                if n.get("nutrientName") == "Energy":
                    return f"{n.get('value')} {n.get('unitName')}"
        return "Nutritional info not found"
    except Exception as e:
        return f"API lookup failed: {e}"

def main():
    # 1. Check if an image path was provided
    if len(sys.argv) < 2:
        print("Usage: python3 detect_food.py <path_to_image>")
        print("Example: python3 detect_food.py my_lunch.jpg")
        sys.exit(1)

    image_path = sys.argv[1]

    if not os.path.exists(image_path):
        print(f"Error: Image '{image_path}' not found.")
        sys.exit(1)

    # 2. Load the ONNX model
    print(f"Loading model '{MODEL_PATH}'...")
    model = YOLO(MODEL_PATH)

    # 3. Run inference on the image
    print(f"Running inference on '{image_path}'...")
    results = model.predict(source=image_path, conf=0.4, save=True)

    # 4. Parse detected items and fetch nutrition
    print("\n--- DETECTION & NUTRITION RESULTS ---")
    detected_classes = set()

    for result in results:
        boxes = result.boxes
        for box in boxes:
            class_id = int(box.cls[0])
            class_name = model.names[class_id]
            confidence = float(box.conf[0])
            
            # Avoid duplicate API calls for the same item in one image
            if class_name not in detected_classes:
                detected_classes.add(class_name)
                nutrition = get_basic_nutrition(class_name)
                print(f"• Item: {class_name.capitalize()} (Conf: {confidence*100:.1f}%)")
                print(f"  Calories: {nutrition}\n")

    if not detected_classes:
        print("No food items detected above confidence threshold.")

    # 5. Output location of saved image
    saved_dir = results[0].save_dir
    print(f"Annotated output image saved to directory: {saved_dir}/")

if __name__ == "__main__":
    main()