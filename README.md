# Food Detection & Nutrition Estimator

A computer vision project that uses a YOLO object detection model to identify food items in an image and retrieves calorie information for each detected food using the USDA FoodData Central API.

View an [example image](https://files.catbox.moe/4gfdf0.jpg)

## The Algorithm

This project uses a trained YOLO object detection model to identify food items in an input image. After detecting each unique food item, the program sends a request to the USDA FoodData Central API to retrieve nutritional information for that food.

The program performs the following steps:

1. Loads the trained YOLO model (`food_model.onnx`).
2. Reads an input image provided by the user.
3. Detects food items in the image.
4. Identifies the name of each detected food.
5. Searches the USDA FoodData Central database for nutritional information.
6. Displays the detected foods and their calorie information in the terminal.
7. Saves an annotated copy of the image with bounding boxes around each detected food.

## Running this project

### 1. Download the project

You can either:

**Option 1 – Download as a ZIP (Recommended for beginners)**

* Click the green **Code** button on the GitHub repository.
* Click **Download ZIP**.
* Extract the ZIP file to a folder on your computer.

**Option 2 – Clone with Git**

If you have Git installed, open a terminal or Command Prompt and run:

```bash
git clone https://github.com/Elias1198/My-AI-Project.git
```

Then navigate into the project folder:

```bash
cd your_folder
```

### Opening a terminal in the project folder

**Windows**

* Open the project folder in File Explorer.
* Right-click inside the folder and select **Open in Terminal** (or **Open PowerShell window here** on older versions of Windows).

**Linux**

* Open the project folder in your file manager.
* Right-click inside the folder and select **Open Terminal Here**.

**macOS**

* Open Terminal and navigate to the project folder using the `cd` command, or enable **New Terminal at Folder** in Finder services.

Once your terminal is inside the project folder, continue with the installation steps below.


### 2. Install the required libraries

Open a terminal inside the project folder and run:

```bash
pip install ultralytics requests onnxruntime
```

### 3. Get a USDA API Key

This project uses the USDA FoodData Central API to retrieve nutritional information.

1. Visit the USDA FoodData Central website:
   https://fdc.nal.usda.gov/

2. Click **API KEY SIGN UP** (or go directly to the API documentation).

3. Complete the registration form using your email address.

4. After registering, you will receive an API key.

5. Open `detect_food.py` and replace:

```python
USDA_API_KEY = "YOUR_API_KEY"
```

with your personal API key.

### 4. Place the model in the project folder

Make sure the trained model file is located in the project directory:

```text
food_model.onnx
```

### 5. Run the program

Run the program from a terminal using:

```bash
python3 detect_food.py your_image.jpg
```

Example:

```bash
python3 detect_food.py pizza.jpg
```

### Example Output

```text
--- DETECTION & NUTRITION RESULTS ---

• Item: Pizza (Conf: 96.3%)
  Calories: 266 KCAL

• Item: Apple (Conf: 91.4%)
  Calories: 52 KCAL
```

The annotated image containing the detected food items will be saved automatically in the `runs/detect/` directory.

[View a video explanation here](https://files.catbox.moe/wbo55b.mp4)
