# Spam Detection Web App

A Flask-based web application that uses machine learning to detect spam messages. The app uses a trained TF-IDF vectorizer and spam classifier model to analyze text messages and determine whether they are spam or not.

## Features

- 🔍 Real-time spam detection
- 🎨 Modern, responsive UI with gradient design
- 🤖 Machine Learning powered classification
- 📝 Simple text input interface
- ⚡ Fast prediction results

## Technologies Used

- **Flask** - Web framework
- **Python** - Backend programming language
- **Scikit-learn** - Machine learning model
- **TF-IDF** - Text vectorization
- **HTML/CSS** - Frontend interface

## Project Structure

```
Gen ai/
│
├── app.py                          # Main Flask application
├── tfidf_vectorizer.pkl            # Trained TF-IDF vectorizer
├── spam_classifier_model.pkl       # Trained spam classifier model
├── static/
│   └── style.css                   # Styling for the web interface
└── templates/
    └── index.html                  # Main HTML template
```

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## Installation

1. Clone or download this repository

2. Install the required dependencies:
```bash
pip install flask scikit-learn
```

3. Ensure the trained model files are present:
   - `tfidf_vectorizer.pkl`
   - `spam_classifier_model.pkl`

## Usage

1. Run the Flask application:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://127.0.0.1:5000
```

3. Enter a message in the text area and click the predict button to check if it's spam or not

## How It Works

1. **User Input**: User enters a text message through the web interface
2. **Preprocessing**: The message is transformed using the pre-trained TF-IDF vectorizer
3. **Prediction**: The transformed message is passed to the spam classifier model
4. **Result**: The app displays whether the message is "SPAM" or "NOT SPAM"

## Model Information

The application uses:
- **TF-IDF Vectorizer**: Converts text messages into numerical feature vectors
- **Spam Classifier**: Pre-trained machine learning model that classifies messages as spam or not spam

## Development

To run in development mode with debug enabled:
```bash
python app.py
```

The debug mode is enabled by default in the application, which allows for:
- Auto-reloading on code changes
- Detailed error messages
- Interactive debugger

## API Endpoints

- `GET /` - Renders the home page
- `POST /predict` - Accepts form data with a message and returns prediction

## Future Enhancements

- Add confidence scores for predictions
- Support for multiple languages
- Batch message processing
- Model retraining interface
- Export prediction history
- API endpoint for programmatic access

## License

This project is open source and available for educational purposes.

## Contributing

Feel free to fork this project and submit pull requests for any improvements.
