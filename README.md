# 🎗️ Breast Cancer Prediction Using Machine Learning

A Machine Learning-based web application that predicts whether a breast tumor is **Benign or Malignant** using five diagnostic features. The application uses a Random Forest Classifier and a Flask-based web interface to accept user inputs and display prediction results with a model confidence score.

## 📌 Project Overview

Breast cancer is one of the most common types of cancer worldwide. Early detection and proper diagnosis are important for effective treatment.

This project demonstrates how Machine Learning can be used to classify breast tumor measurements into two categories:

- **Benign (0):** Cancer not detected by the model.
- **Malignant (1):** Cancer detected by the model.

Users can enter five tumor measurements through a web interface and receive a prediction from the trained Random Forest model.

## ✨ Features

- User-friendly web interface built using HTML and CSS.
- Five numerical input features.
- Random Forest classification algorithm.
- Prediction of Benign or Malignant classes.
- Model confidence score displayed as a percentage.
- Flask backend for processing user inputs and generating predictions.

## 🧠 Machine Learning Model

**Algorithm:** Random Forest Classifier

**Model Configuration:**
- Number of estimators: 500
- Random state: 42
- Train-test split: 80:20

### Input Features

| Feature | Description |
|---|---|
| `radius_mean` | Mean distance from the center to points on the tumor perimeter |
| `texture_mean` | Mean variation in grayscale intensity |
| `perimeter_mean` | Mean tumor perimeter |
| `smoothness_mean` | Mean local variation in radius lengths |
| `compactness_mean` | Mean compactness measurement |

### Prediction Output

| Prediction | Meaning |
|---|---|
| 0 | Benign |
| 1 | Malignant |

The application also displays the model's predicted probability for the selected class as a confidence percentage.

## 🛠️ Technologies Used

- Python
- Flask
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- HTML5
- CSS3

## 📂 Project Structure

```text
Breast-Cancer-Prediction/
│
├── app.py
│
├── templates/
│   └── home.html
│
├── dataset/
│   └── breast-cancer-data.csv
│
├── requirements.txt
│
├── .gitignore
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone (https://github.com/suyash01-ggv/breastcancerpredict.git)
```

### 2. Navigate to the project directory

```bash
cd Breast-Cancer-Prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

### 5. Open in your browser

Visit:

```text
http://127.0.0.1:5000
```

Enter the five tumor measurements and click the **Predict** button to view the result.

## 🔄 Application Workflow

1. User enters five tumor measurement values.
2. Flask receives the submitted form data.
3. The Random Forest model processes the input.
4. The model predicts the tumor classification.
5. The application displays the predicted class and confidence score.

## 🚀 Future Improvements

- Save and load the trained model instead of training it on every prediction.
- Improve prediction performance through feature engineering and hyperparameter tuning.
- Add model evaluation metrics such as precision, recall, F1-score and confusion matrix.
- Improve the user interface and add interactive visualizations.
- Deploy the application online.

## ⚠️ Disclaimer

This project is developed for educational and machine learning demonstration purposes only. Its predictions are not a substitute for professional medical advice, diagnosis, or treatment. The displayed confidence score represents the model's predicted probability and does not indicate clinical certainty.

## 👨‍💻 Author

**Suyash Gupta**

GitHub: [suyash01-ggv](https://github.com/suyash01-ggv)

---

⭐ If you find this project interesting, consider giving the repository a star!
