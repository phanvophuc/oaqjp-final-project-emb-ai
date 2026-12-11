# Final project

## Emotion Detector – Watson NLP and Flask

An IBM Skills Network final project that recognizes anger, disgust, fear, joy and sadness using the Watson NLP emotion prediction service.

## Run in Skills Network Labs
```bash
python3 -m pip install -r requirements.txt
python3 server.py
```
Open the port 5000 preview. Enter English text and select Run Sentiment Analysis. Empty inputs display an error.

## Verify
```bash
bash evidence.sh
```
This records actual Watson responses, package validation, unit tests and pylint output under evidence/. The live Watson service must be reachable; no local predictions are substituted. To capture deployment evidence, use the port preview and save the actual browser screenshots as 6b_deployment_test.png and 7c_error_handling_interface.png.

## Files
- EmotionDetection/emotion_detection.py: Watson request, formatted scores, HTTP 400 handling.
- EmotionDetection/__init__.py: package export.
- test_emotion_detection.py: five live Watson integration unit tests.
- server.py: Flask application.
