The Tongue Twister Evaluator is a fun and interactive Python project built using Streamlit that allows users to test and improve their pronunciation skills. The app evaluates how clearly a person can pronounce tongue twisters by analyzing their recorded or uploaded voice.

Users can either record their voice directly in the app or upload an audio file of them saying a tongue twister. The application then:

Transcribes the audio using speech recognition.

Compares the spoken words to the original tongue twister text.

Calculates an accuracy score showing how clearly and correctly the user pronounced it.

Provides feedback with color-coded results and suggestions for improvement.

⚙️ Features:

🎤 Record or upload your voice.

🗣️ Speech-to-text conversion using Python libraries.

📊 Similarity score between spoken and actual tongue twister.

💬 Feedback on pronunciation accuracy.

🌈 Simple, user-friendly Streamlit interface.

🧩 Technologies Used:

Python

Streamlit – for the web interface

SpeechRecognition or Whisper – for audio transcription

difflib – for calculating text similarity

pydub / soundfile – for handling audio files

🚀 How It Works:

The user inputs or selects a tongue twister.

The user records or uploads their audio.

The system transcribes the audio.

The text is compared with the original tongue twister.

The app displays the pronunciation accuracy score and feedback.

🧾 Example:

Tongue Twister:

“She sells seashells by the seashore.”

User Pronunciation (Detected):

“She sells seashells by the see shore.”

Result:
✅ Accuracy: 93%
💡 Feedback: Excellent! Try to emphasize “seashore” more clearly.
