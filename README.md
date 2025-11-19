# 🌍 Water Quality Prediction System

Machine Learning + Streamlit Deployment
**Aligned with UN SDG 6 – Clean Water and Sanitation**

## 📌 Project Overview

This project uses machine learning to classify drinking water as **safe or unsafe** based on chemical and physical properties. It includes a fully deployed **multi-page Streamlit web app** that allows users to:

* Input real-world water testing values
* Receive safety predictions instantly
* Access educational resources on water purification
* Learn about the project mission and SDG alignment

The model is trained using data from two CSV files:

* `train_dataset.csv`
* `test_dataset.csv`

A final trained model is saved as:

```
random_forest_model.pkl
```

and loaded directly into the Streamlit app.

---

## 🎯 UN Sustainable Development Goal Alignment

### **SDG 6 – Clean Water and Sanitation**

This project contributes to SDG Target 6.1:

> "Achieve universal and equitable access to safe and affordable drinking water for all."

The solution helps communities that lack:

* Laboratory testing facilities
* Scientific expertise
* Rapid feedback on water safety

It provides a free, portable tool that improves decision-making on water use and treatment.

---

## 🤖 AI & Software Engineering Principles Applied

### **Machine Learning**

* Random Forest classifier
* Handles non-linear relationships
* Works well even with noisy real-world data

### **Automation**

* Automated data preprocessing
* Reusable pipeline for loading and scaling input values

### **Testing & Reliability**

* Model evaluated using accuracy and F1-Score
* User input validation in the Streamlit interface

### **Scalable Engineering**

* Modular code structure
* Future support for mobile, cloud, or API integration

---

## ⚖️ Ethical Considerations

### 1. **Bias and Fairness**

* Dataset reviewed for missing and inconsistent values
* No demographic variables were included
* Reduces risk of discriminatory predictions

### 2. **Environmental Sustainability**

* Efficient model (Random Forest, not deep learning)
* Low computational footprint
* Runs on low-resource local computers

### 3. **Responsible Use**

Predictions:

* Do **not replace laboratory testing**
* Provide early guidance, especially in rural areas

Users are reminded in the app that:

> Unsafe water should not be consumed until verified or treated.

---

## 📂 Project Structure

```
AI-FINAL-PROJECT/
│
├── Water Probability/
│     ├── train_dataset.csv
│     ├── test_dataset.csv
│
├── streamlit_app/
│     ├── app.py
│     ├── random_forest_model.pkl
│     └── pages/
│          ├── 1_About.py
│          ├── 2_Predict.py
│          └── 3_Resources.py
│
└── documentation.md  (or Word version)
```

---

## 🚀 Running the Application

### Install Requirements

```
pip install streamlit scikit-learn pandas numpy
```

### Run Streamlit App

```
streamlit run streamlit_app/app.py
```

The app will open in your browser.

---

## 🧠 Model Training

To retrain the model:

```
python train_model.py
```

This will:

* Load the dataset
* Train the model
* Save a new `random_forest_model.pkl`

---

## 📚 Where to Edit Resources Page

In:

```
streamlit_app/pages/3_Resources.py
```

Look for placeholders:

```
st.write("[Click here to read more](false)")
```

Replace `false` with real URLs, e.g.:

```
st.write("[WHO Guide on Water Purification](https://www.who.int/water_sanitation)")
```

---

## 🏁 Future Improvements

* Mobile app (Android via Kivy or Flutter)
* SMS/USSD offline access for rural regions
* Support for biological contamination (e.g., E. coli counts)
* Web API deployment for NGOs and schools

---

## 📜 License

This project is free for academic and community use.

---

## ✨ Acknowledgments

* Scikit-learn
* Streamlit
* WHO Drinking Water Safety Guidelines
* UN SDG reference materials
