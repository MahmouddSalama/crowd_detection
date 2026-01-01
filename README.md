# Crowd Detection

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](#)

Short, production-ready Flask API and model artifacts for predicting crowd presence, crowd type, and expected duration from event metadata and time.

## Table of Contents

- Features
- Tech Stack
- Project Structure
- Installation
- Usage
- Configuration / Environment Variables
- Requirements / Dependencies
- Running Tests
- Contributing
- License
- Acknowledgements

## Features

- Predicts whether a location/event is likely to be crowded
- Returns the crowd type and expected duration when crowded
- Provides a lightweight Flask HTTP API for model inference

## Tech Stack

- Python 3.8+
- Flask for the HTTP API
- TensorFlow / Keras for model artifacts
- scikit-learn (preprocessing, label encoders, joblib persistence)
- pandas / numpy for data handling

## Project Structure

- data/: dataset CSV files used for training
- weights/: persisted model artifacts and encoders (.h5, .pkl)
- api/: Flask API and model wrapper code
- model.ipynb: training and experimentation notebook

Key files:

- [api/api.py](api/api.py) — Flask app exposing `/detect`
- [api/methods.py](api/methods.py) — model-loading and prediction helpers
- [model.ipynb](model.ipynb) — training and exploratory notebook

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
cd crowd_detection
```

2. (Recommended) Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

Notes:

- TensorFlow is large; if you plan to use GPU acceleration, follow the official TensorFlow GPU installation instructions for your platform.

## Usage

Start the Flask API (development mode):

```bash
python api/api.py
```

By default the server listens on `0.0.0.0:5000` and exposes the endpoint `POST /detect`.

Example `curl` request:

```bash
curl -X POST http://localhost:5000/detect \
  -F "Start_long=10.0" \
  -F "Start_late=20.0" \
  -F "end_ong=11.0" \
  -F "end_late=21.0" \
  -F "start_time=08:30 AM" \
  -F "weather=sunny"
```

The API returns JSON similar to:

```json
{
  "result": {
    "is_crowded": "Yes",
    "crowd_type": "Large Gathering",
    "expected_duration": "45.23 minutes"
  }
}
```

## Configuration / Environment Variables

This project does not currently read configuration from environment variables. To run in different environments you may wish to:

- Set `FLASK_ENV=production` and use a WSGI server (Gunicorn / uWSGI) for production deployment.
- Add environment-driven configuration for model paths and logging levels.

Model artifact paths are currently hard-coded in `api/methods.py` to the `weights/` directory.

## Requirements / Dependencies

All Python dependencies are listed in `requirements.txt`.

Basic dependencies detected from the codebase:

- Flask
- pandas
- numpy
- scikit-learn
- tensorflow
- joblib
- matplotlib (used in notebook)
- seaborn (used in notebook)

See `requirements.txt` for suggested pinned versions.

## Running Tests

There are no automated tests included in this repository. Recommended next steps:

- Add a small test suite (pytest) for prediction behavior and API contract.

## Contributing

Contributions are welcome. A simple suggested workflow:

1. Fork the repository
2. Create a feature branch
3. Open a pull request with a clear description of your changes

Please add tests for any new logic and keep changes focused.

## License

This repository does not include a LICENSE file. If you intend to publish this project, add a license such as the MIT License. Example:

```
MIT License

Copyright (c) YEAR AUTHOR

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

## Acknowledgements

- This project includes TensorFlow-trained model artifacts and scikit-learn preprocessing stored in `weights/`.

---

If you'd like, I can:

- Add a minimal `LICENSE` (e.g., MIT)
- Add a simple `Dockerfile` and `docker-compose.yml` for deployment
- Add tests and a CI badge (GitHub Actions)

Tell me which of the above you'd like next.
