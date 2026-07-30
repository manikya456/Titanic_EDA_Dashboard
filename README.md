# Titanic EDA Dashboard

An interactive Streamlit dashboard for exploring passenger survival patterns in the Titanic dataset.

The dataset was cleaned in Google Colab first, then the cleaned CSV was downloaded into this project and used to build the dashboard.

## Features

- Clean, polished landing section with a dark glassmorphism-style UI
- Interactive filters for passenger class, gender, embarkation port, age, fare, and survival status
- Survival-focused visuals built with Plotly
- Summary metrics and a filtered passenger snapshot table

## Project Structure

- `app.py` - Streamlit dashboard entry point
- `titanic_cleaned_kaggle.csv` - cleaned Titanic dataset used by the app
- `requirements.txt` - Python dependencies

## Getting Started

### 1. Create and activate a virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the app

```bash
streamlit run app.py
```

## Notes

- Data cleaning was done in Google Colab before bringing the final cleaned dataset into this repo.
- The dashboard expects `titanic_cleaned_kaggle.csv` to stay in the project root.
- If you add new dependencies, update `requirements.txt` so the app remains reproducible.
