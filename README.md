# Final project

Emotion detection application using the Watson NLP emotion prediction service.

## Setup

From this directory, install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the application

```bash
python server.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000), enter text, and select
**Run Emotion Detection**. The first run requires access to the Watson NLP
emotion prediction endpoint.

## Run tests

```bash
python -m unittest discover -s . -p "test_*.py" -v
```

## Static analysis

```bash
python -m pylint server.py
```

## Deployment screenshots

- [Application deployment](./6b_deployment_test.png)
- [Blank-input error handling](./7c_error_handling_interface.png)

The HTTP API is available at `/emotionDetector?textToAnalyze=...`. It returns
the five emotion scores and the dominant emotion as a formatted response.
Empty input is rejected with HTTP 400.
