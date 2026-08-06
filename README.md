# NutritionAI

NutritionAI is a computer vision project that estimates the nutritional content of a meal from a single image. The model is trained using the Nutrition5k dataset and predicts several nutritional values, including calories, mass, fat, carbohydrates, and protein.

## Features

* Predicts:

  * Calories
  * Total Mass (g)
  * Fat (g)
  * Carbohydrates (g)
  * Protein (g)
* Built with PyTorch
* Uses MobileNetV3-Small as the neural network architecture
* Trained on the Nutrition5k dataset
* Designed to run efficiently on embedded devices such as the NVIDIA Jetson Orin

---

## Dataset

This project uses the **Nutrition5k** dataset developed by Google Research.

The dataset contains thousands of real meal images paired with nutritional information, including:

* Calories
* Mass
* Fat
* Carbohydrates
* Protein

The dataset is **not included** in this repository.

Dataset:
https://github.com/google-research-datasets/Nutrition5k

---

## Project Structure

```text
.
├── images/                 # Extracted training images (not included)
├── training_data.csv        # Generated training labels
├── train.py                 # Model training
├── infer.py                 # Run predictions
├── nutrition_model.pt       # Trained model
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/USERNAME/NutritionAI.git
cd NutritionAI
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## Training

1. Download the Nutrition5k dataset.
2. Extract the RGB images from `dish_images.pkl`.
3. Generate `training_data.csv`.
4. Run:

```bash
python train.py
```

The trained model will be saved as:

```text
nutrition_model.pt
```

---

## Running Inference

```bash
python infer.py --image example.jpg
```

Example output:

```text
Calories:      412 kcal
Mass:          285 g
Fat:           17.4 g
Carbohydrates: 36.1 g
Protein:       28.7 g
```

---

## Model

* Architecture: MobileNetV3-Small
* Framework: PyTorch
* Loss Function: Mean Absolute Error (L1 Loss)
* Input Resolution: 128 × 128 pixels

---

## Future Improvements

* Ingredient recognition
* Portion size estimation
* Better generalization to restaurant meals
* Mobile application
* Real-time camera inference

---

## Disclaimer

This model provides nutritional estimates based on visual appearance only. Predictions are approximations and should not be considered a substitute for professional nutritional analysis.

---

## License

This project is intended for educational purposes.
