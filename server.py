from flask import Flask, request, render_template
from EmotionDetection.emotion_detection import emotion_detector
app = Flask("__init__")

@app.route("/emotionDetector")
def emo_detector():
    text_to_analyze = request.args.get('textToAnalyze') # Retrieve the text to analyze from the request arguments
    response = emotion_detector(text_to_analyze) # Pass the text to the emotion_detector function and store the response
    # Extract the emotions from the response
    anger = response['anger']
    disgust = response['disgust']
    fear = response['fear']
    joy = response['joy']
    sadness = response['sadness']
    dominant_emotion = response['dominant_emotion']

    # Check if the labelresponse is None, indicating an error or invalid input
    if response['dominant_emotion'] is None:
        return "Invalid input! Try again."

    else:
        # Return a formatted string with the emotions
        return f"For the given statement, the system response is anger: {anger}, disgust: {disgust}, fear: {fear}, joy: {joy} and sadness: {sadness}. The dominant emotion is {dominant_emotion}"

@app.route("/")
def render_index_page():
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

 
