<div align="center">
  <h1>📊 Student Academic Performance Predictor (Linear Regression)</h1>
  <p>A supervised Machine Learning regression model built with <b>Scikit-Learn</b> using <b>Linear Regression</b> to predict a student's exam percentage based on their daily <b>Hours of Study</b>.</p>

  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
  <img src="https://img.shields.io/badge/Algorithm-Linear_Regression-10B981?style=for-the-badge" />
</div>

---

## 🎯 Problem Statement

Estimate a student's expected exam percentage based on the number of hours they study during exam time using a simple **Linear Regression** model.

---

## ⚙️ How It Works

1. **Data Preparation:** Loads study hours (`2` to `10`) and corresponding exam percentages (`50%` to `95%`) into a Pandas DataFrame.
2. **Train-Test Split:** Splits the dataset into 80% training and 20% testing sets (`random_state=42`).
3. **Model Training:** Fits a `LinearRegression` model to learn the linear relationship between study hours and academic percentage.
4. **Interactive Prediction:** Takes the number of study hours from the user via terminal input and outputs the predicted exam percentage formatted to 2 decimal places.

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **Libraries:** `numpy`, `pandas`, `scikit-learn` (`LinearRegression`, `train_test_split`)

---

## 🚀 Installation & Usage

```bash
git clone [https://github.com/KiafAhmadKhan/Student-Academic-Performance-Predictor.git](https://github.com/KiafAhmadKhan/Student-Academic-Performance-Predictor.git)
cd Student-Academic-Performance-Predictor
pip install numpy pandas scikit-learn
python main.py

(Replace main.py with your actual .py filename.)

Example Output
Plaintext
Enter the number of hours you studied: 7.5
Predicted study percentage for 7.5 hours of study is: 82.50%

👨‍💻 Author
Kaif Ahmad Khan

