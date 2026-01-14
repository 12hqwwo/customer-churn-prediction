# 📊 Customer Churn Prediction

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-337AB7?style=for-the-badge&logo=xgboost&logoColor=white)

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c?style=for-the-badge&logo=python&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-3776AB?style=for-the-badge&logo=python&logoColor=white)

![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Maintained](https://img.shields.io/badge/Maintained-Yes-brightgreen?style=for-the-badge)
![Stars](https://img.shields.io/github/stars/12hqwwo/customer-churn-prediction?style=for-the-badge)
![Forks](https://img.shields.io/github/forks/12hqwwo/customer-churn-prediction?style=for-the-badge)

</div>

---

## 🎯 Overview

A comprehensive machine learning solution for predicting customer churn with end-to-end implementation including data processing, model training, API deployment, and interactive frontend. 

This project implements advanced machine learning techniques to predict customer churn, helping businesses identify at-risk customers and take proactive retention measures.  The solution includes data preprocessing, multiple ML algorithms, model interpretation with SHAP, and a complete deployment stack. 

## ✨ Features

- 🤖 **Multiple ML Models**: Implementation of various algorithms including XGBoost, Random Forest, and Gradient Boosting
- 📈 **Model Interpretability**: SHAP values for explainable AI and feature importance analysis
- ⚖️ **Imbalanced Data Handling**: Advanced techniques using imbalanced-learn (SMOTE, ADASYN)
- 🚀 **REST API**: FastAPI-based high-performance API for real-time predictions
- 💻 **Interactive Frontend**: Beautiful Streamlit dashboard for easy interaction
- 📊 **Comprehensive Visualization**: In-depth analysis with Matplotlib and Seaborn
- 🔄 **End-to-End Pipeline**: Complete workflow from data preprocessing to deployment
- 📦 **Model Persistence**: Efficient model saving and loading with joblib

## 🏗️ Project Structure

```
customer-churn-prediction/
├── 📁 data/                   # Dataset directory
│   ├── raw/                   # Raw data files
│   └── processed/             # Processed data files
├── 📓 notebooks/              # Jupyter notebooks for EDA and experiments
│   └── notebook. ipynb         # Main analysis notebook
├── 📂 src/                    # Source code
│   ├── api/                   # FastAPI backend
│   │   ├── main.py           # API endpoints
│   │   └── schemas.py        # Pydantic models
│   ├── frontend/              # Streamlit frontend
│   │   └── app.py            # Dashboard application
│   └── model/                 # Model training and preprocessing
│       ├── train.py          # Training pipeline
│       ├── preprocess.py     # Data preprocessing
│       └── predict.py        # Prediction module
├── 💾 saved_models/           # Trained model artifacts
│   ├── model. pkl             # Serialized model
│   └── scaler.pkl            # Feature scaler
├── 📋 requirements.txt        # Project dependencies
├── 🚫 .gitignore
└── 📖 README.md
```

## 🛠️ Technologies Used

### Machine Learning & Data Science
| Technology | Purpose |
|------------|---------|
| ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) | Core programming language |
| ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat&logo=scikit-learn&logoColor=white) | ML algorithms and tools |
| ![XGBoost](https://img.shields.io/badge/XGBoost-337AB7?style=flat&logo=xgboost&logoColor=white) | Gradient boosting framework |
| ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white) | Data manipulation |
| ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat&logo=numpy&logoColor=white) | Numerical computing |
| ![imbalanced-learn](https://img.shields.io/badge/imbalanced--learn-FF6F00?style=flat) | Handling imbalanced datasets |
| ![SHAP](https://img.shields.io/badge/SHAP-FF0000?style=flat) | Model interpretability |

### Visualization
| Technology | Purpose |
|------------|---------|
| ![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c?style=flat) | Static visualizations |
| ![Seaborn](https://img.shields.io/badge/Seaborn-3776AB?style=flat) | Statistical graphics |

### Web & API
| Technology | Purpose |
|------------|---------|
| ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white) | Backend REST API |
| ![Uvicorn](https://img.shields.io/badge/Uvicorn-499848?style=flat) | ASGI server |
| ![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=flat&logo=pydantic&logoColor=white) | Data validation |
| ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white) | Interactive frontend |

## 📋 Prerequisites

```bash
Python 3.8 or higher
pip package manager
Virtual environment (recommended)
```

## 🚀 Installation

1. **Clone the repository:**
```bash
git clone https://github.com/12hqwwo/customer-churn-prediction.git
cd customer-churn-prediction
```

2. **Create a virtual environment (recommended):**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/MacOS
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## 💻 Usage

### 📊 Training the Model

Navigate to the notebooks directory and run the Jupyter notebook:
```bash
jupyter notebook notebooks/notebook.ipynb
```

Or train using the training script:
```bash
python src/model/train.py
```

### 🚀 Running the API

Start the FastAPI server:
```bash
cd src/api
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

API documentation will be available at: 
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

### 💻 Running the Frontend

Launch the Streamlit dashboard:
```bash
cd src/frontend
streamlit run app.py
```

The frontend will open in your browser at:  `http://localhost:8501`

## 📊 Model Performance

The project implements multiple models with comprehensive performance comparison: 

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|-------|----------|-----------|--------|----------|---------|
| Logistic Regression | TBD | TBD | TBD | TBD | TBD |
| Random Forest | TBD | TBD | TBD | TBD | TBD |
| XGBoost | TBD | TBD | TBD | TBD | TBD |
| Gradient Boosting | TBD | TBD | TBD | TBD | TBD |

### Evaluation Metrics
- ✅ **Accuracy**: Overall correctness
- 🎯 **Precision**: True positive rate
- 📈 **Recall**:  Sensitivity
- ⚖️ **F1-Score**:  Harmonic mean of precision and recall
- 📊 **ROC-AUC**: Area under the curve
- 🔲 **Confusion Matrix**: Detailed classification results

## 🔍 Model Interpretability

SHAP (SHapley Additive exPlanations) values are used to explain:
- 📌 **Feature Importance**: Global feature impact
- 🎯 **Individual Predictions**: Why specific predictions were made
- 🌍 **Global Model Behavior**: Overall model decision patterns
- 📊 **Dependency Plots**: Feature interaction analysis

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/predict` | Make churn predictions |
| `POST` | `/batch-predict` | Batch predictions |
| `GET` | `/health` | Health check endpoint |
| `GET` | `/model-info` | Get model metadata |
| `GET` | `/feature-importance` | Get feature importance |

### Example Request

```python
import requests

url = "http://localhost:8000/predict"
data = {
    "customer_id": "12345",
    "features": {
        "tenure": 12,
        "monthly_charges":  70. 5,
        "total_charges": 846.0,
        # ... other features
    }
}

response = requests.post(url, json=data)
print(response.json())
```

## 🎨 Frontend Features

- 📊 **Interactive Dashboard**: Real-time predictions
- 📈 **Visualizations**: Charts and graphs
- 🔍 **Feature Analysis**:  SHAP plots
- 📥 **Batch Upload**: CSV file upload for bulk predictions
- 📤 **Export Results**: Download prediction results

## 🤝 Contributing

Contributions are welcome!  Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**12hqwwo**
- GitHub: [@12hqwwo](https://github.com/12hqwwo)
- Repository: [customer-churn-prediction](https://github.com/12hqwwo/customer-churn-prediction)

## 🙏 Acknowledgments

- Thanks to all contributors and the open-source community
- Built with ❤️ using modern ML and web technologies
- Special thanks to the scikit-learn and XGBoost teams

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

## 🗺️ Roadmap

- [ ] Add Docker support
- [ ] Implement CI/CD pipeline
- [ ] Add more ML models
- [ ] Create comprehensive test suite
- [ ] Deploy to cloud platform
- [ ] Add real-time monitoring

---

<div align="center">

⭐ **If you find this project useful, please consider giving it a star!** ⭐

Made with ❤️ by [12hqwwo](https://github.com/12hqwwo)

</div>
