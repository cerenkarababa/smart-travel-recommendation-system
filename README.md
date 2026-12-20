# Smart Travel Recommendation System

A machine learning-based travel recommendation web application developed as an academic project.

Smart Travel helps users discover travel destinations through personalized recommendations generated using a Random Forest machine learning model.

## Project Overview

The system combines a Flask web application, PostgreSQL database, and machine learning model to provide travel destination recommendations.

Users can create an account, log in, explore destinations using an interactive world map, and discover travel recommendations.

## Features

- User registration and authentication
- Personalized travel destination recommendations
- Random Forest machine learning model
- Interactive world map
- Destination images and details
- Destination filtering and exploration
- PostgreSQL database integration
- Recommendation persistence
- Multilingual interface

## Technologies Used

| Category | Technologies |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | PostgreSQL |
| Database Management | Docker, DBeaver |
| Machine Learning | scikit-learn, Random Forest |
| Data Processing | pandas, NumPy |
| Model Persistence | joblib |
| Authentication | Flask-Login, Werkzeug |
| Version Control | Git, GitHub |

## System Architecture

```mermaid
flowchart TD
    A[User / Browser] --> B[Frontend]
    B --> C[Flask Backend]
    C --> D[Authentication]
    C --> E[Recommendation API]
    E --> F[Data Preprocessing]
    F --> G[Random Forest Model]
    C --> H[(PostgreSQL Database)]
    G --> H
    H --> C
    C --> B
```

## Dataset

The project uses the Stravl travel preference dataset.

The dataset contains user travel preferences and destination-related information used for preprocessing and machine learning model training. Raw dataset files are excluded from version control; obtain them from the dataset source and place them in `data/raw/` before running the preprocessing and training steps.

Dataset source:
[Stravl-Data GitHub Repository](https://github.com/Stravl/Stravl-Data)

Raw dataset files are stored in the `data/raw/` directory.

## Machine Learning Model

A Random Forest Classifier was trained using the processed travel preference dataset.

### Model Training Results

| Metric | Value |
|---|---:|
| Processed Records | 786,940 |
| Number of Features | 1,642 |
| Training Records | 630,265 |
| Testing Records | 156,675 |
| Model | Random Forest Classifier |
| Accuracy | 65.15% |

The trained model is saved using joblib.

The trained Random Forest model artifact is currently included in this repository at the path shown below. The processed feature data (`data/processed/training_data.joblib`) is generated locally by the preprocessing step and is intentionally excluded from version control. The recommendation API needs this processed file to load the feature encoder before generating recommendations.

Model version: `random_forest_v1`

Model file:
`models/random_forest_model.joblib`

## Database

The application uses PostgreSQL to store user accounts, destinations, preferences, feedback, and recommendations.

Main database tables:

- `users`
- `auth_accounts`
- `destinations`
- `travel_preferences`
- `destination_feedback`
- `recommendations`

Database schema files are located in the `db/` directory.

## Project Structure

```text
smart-travel-recommendation-system/
├── app/
│   ├── auth.py
│   ├── routes.py
│   ├── models.py
│   ├── database.py
│   ├── data_preprocessing.py
│   ├── train_model.py
│   ├── save_recommendations.py
│   ├── search_commons_images.py
│   ├── populate_commons_images.py
│   ├── templates/
│   │   ├── index.html
│   │   ├── login.html
│   │   └── register.html
│   └── static/
├── data/
│   ├── raw/
│   └── processed/
├── db/
│   ├── schema.sql
│   └── create_auth_accounts.sql
├── models/
│   ├── random_forest_model.joblib
├── scripts/
│   ├── inspect_dataset.py
│   └── import_dataset.py
├── .env.example
├── docker-compose.yml
├── requirements.txt
├── README.md
└── run.py
```

## Installation and Setup

### Prerequisites

- Python 3.11 or later
- Docker Desktop
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/cerenkarababa/smart-travel-recommendation-system.git
cd smart-travel-recommendation-system
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the example environment file:

```bash
cp .env.example .env
```

Update the database credentials and application secret key in `.env`.

- Replace `SECRET_KEY` with a long, random value. Never use the example value in a deployed environment.
- Set a strong, unique `POSTGRES_PASSWORD` and keep the password in sync with `DATABASE_URL`.
- Keep `FLASK_DEBUG=0` outside local development. The application defaults to debug mode being disabled.
- Keep `COOKIE_SECURE=false` only for local HTTP development. Set `COOKIE_SECURE=true` when serving the application over HTTPS.

Do not share or commit the `.env` file. The repository's `.gitignore` excludes `.env` and other local `.env.*` files while allowing the safe `.env.example` template. Do not put real credentials, API keys, or database dumps in public commits. Raw datasets and generated processed data are excluded by default. The existing trained model file is intentionally tracked in the current repository; review any future model artifacts before committing them.

### 5. Start PostgreSQL

```bash
docker compose up -d
```

### 6. Run the Application

```bash
python run.py
```

Open the application in your browser:

http://127.0.0.1:5001

## Model Training

The Random Forest model is trained using the processed travel preference dataset.

The training pipeline is implemented in:

`app/train_model.py`

The trained model is saved in the `models/` directory and used by the recommendation system. The current model file is tracked in this repository. The generated processed data file (`data/processed/training_data.joblib`) is excluded from version control and must be created locally before using recommendation features. Run `python app/data_preprocessing.py` after the source data has been imported into PostgreSQL. To retrain the model, run `python app/train_model.py`.

## Academic Project

This project was developed as part of a Computer Engineering academic project, combining web development, database management, and machine learning.

## Author

**Ceren Karababa**

GitHub: [cerenkarababa](https://github.com/cerenkarababa)
