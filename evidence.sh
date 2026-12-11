#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")"
mkdir -p evidence
run() {
    local name="$1"; shift
    printf '\n=== %s ===\n' "$name"
    { printf '$'; printf ' %q' "$@"; printf '\n'; "$@"; } 2>&1 | tee "evidence/$name.txt"
    return "${PIPESTATUS[0]}"
}
status=0
run 2b_application_test python3 -c 'from EmotionDetection.emotion_detection import emotion_detector; print(emotion_detector("I love this new technology."))' || status=1
run 3b_formatted_output python3 -c 'from EmotionDetection.emotion_detection import emotion_detector; result = emotion_detector("I am so happy today!"); print(result); assert set(result) == {"anger","disgust","fear","joy","sadness","dominant_emotion"}' || status=1
run 4b_package_test python3 -c 'from EmotionDetection import emotion_detector; print(emotion_detector("I am glad this happened"))' || status=1
run 5b_unit_test python3 -m unittest -v test_emotion_detection || status=1
run 7b_error_test python3 -m unittest -v test_error_handling || status=1
run 8b_static_code_analysis python3 -m pylint server.py || status=1
exit "$status"
