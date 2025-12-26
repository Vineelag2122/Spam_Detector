from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load saved model and vectorizer
with open("tfidf_vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

with open("spam_classifier_model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    message = request.form["message"]

    # preprocess + transform
    message_tfidf = vectorizer.transform([message])

    # predict
    prediction = model.predict(message_tfidf)[0]

    label = "SPAM" if prediction == 1 else "NOT SPAM"

    return render_template("index.html", prediction=label, message=message)

if __name__ == "__main__":
    app.run(debug=True)
