# NutritionAI

A PyTorch computer vision model that estimates the nutritional content of a meal from a single image. The model is trained on the Nutrition5k dataset and predicts calories, mass, fat, carbohydrates, and protein using a MobileNetV3-Small neural network.

Example Prediction: https://files.catbox.moe/4gfdf0.jpg

## The Algorithm

NutritionAI is built using PyTorch and the MobileNetV3-Small neural network architecture. The model was trained using the Nutrition5k dataset, which contains food images paired with nutritional information.

Before training, the dataset was preprocessed by extracting RGB images from the provided pickle file and matching each image with its corresponding nutritional data using the dish ID. These image-label pairs were then stored in a CSV file and loaded using a custom PyTorch `Dataset`.

The training process consists of the following steps:

* Images are resized to 128×128 pixels.
* Images are converted into PyTorch tensors.
* The dataset is split into training, validation, and testing sets.
* Nutrition values (calories, mass, fat, carbohydrates, and protein) are normalized before training.
* MobileNetV3-Small is trained using Mean Absolute Error (L1 Loss) and the AdamW optimizer.
* The trained model is saved as a `.pt` file for inference on other devices such as the NVIDIA Jetson Orin.

The model predicts five numerical outputs:

* Calories (kcal)
* Mass (g)
* Fat (g)
* Carbohydrates (g)
* Protein (g)

## Running this project

1. Clone the repository.

```bash
git clone https://github.com/yourusername/NutritionAI.git
cd NutritionAI
```

2. Install the required Python packages.

```bash
pip install torch torchvision pandas pillow openpyxl
```

3. Download the Nutrition5k dataset from the official repository and extract the RGB images from `dish_images.pkl`.

4. Generate the `training_data.csv` file by matching image filenames with the nutrition information contained in `dishes.xlsx`.

5. Train the model.

```bash
python train.py
```

6. After training completes, the model will be saved as `nutrition_model.pt` and can be loaded for inference.

[View a video explanation here](video link)
