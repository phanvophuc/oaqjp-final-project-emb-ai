#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p evidence
cp EmotionDetection/emotion_detection.py evidence/3a_output_formatting.txt
cp EmotionDetection/emotion_detection.py evidence/7a_error_handling_function.txt
cp server.py evidence/7b_error_handling_server.txt
echo '========== Question 3: 2b_application_creation =========='
printf '%s\n' 'from EmotionDetection.emotion_detection import emotion_detector' 'emotion_detector("I love this new technology.")' 'exit()' | script -q -c 'python3 -i' /dev/null 2>&1 | tee evidence/2b_application_creation.txt
echo '========== Question 5: 3b_formatted_output_test =========='
printf '%s\n' 'from EmotionDetection.emotion_detection import emotion_detector' 'emotion_detector("I am so happy I am doing this")' 'exit()' | script -q -c 'python3 -i' /dev/null 2>&1 | tee evidence/3b_formatted_output_test.txt
echo '========== Question 7: 4b_packaging_test =========='
printf '%s\n' 'from EmotionDetection import emotion_detector' 'emotion_detector("I hate working long hours")' 'exit()' | script -q -c 'python3 -i' /dev/null 2>&1 | tee evidence/4b_packaging_test.txt
echo '========== Unit tests =========='
python3 -m unittest -v test_emotion_detection test_error_handling
echo '========== Pylint =========='
python3 -m pylint server.py | tee evidence/8b_static_code_analysis.txt
