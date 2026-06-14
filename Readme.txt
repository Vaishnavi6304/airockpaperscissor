🤖 AI-Powered Rock Paper Scissors Game

An interactive Rock Paper Scissors game powered by Computer Vision and Artificial Intelligence. The application uses a webcam to detect hand gestures in real time and allows users to play against the computer without touching the keyboard or mouse.

📌 Features

- ✋ Real-time hand gesture detection using a webcam
- 🎯 Recognition of Rock, Paper, and Scissors gestures
- 🧠 AI-powered game logic for computer moves
- 📊 Automatic score tracking
- 🔊 Sound effects for enhanced user experience
- 🎮 Interactive and user-friendly interface
- ⚡ Fast and accurate gesture recognition

🛠️ Tech Stack

- Python – Core programming language
- OpenCV – Webcam access and image processing
- MediaPipe Hands – Hand landmark detection and tracking
- Computer Vision – Gesture recognition
- Object-Oriented Programming (OOP) – Modular and maintainable code structure

🚀 How It Works

1. The webcam captures live video input.
2. MediaPipe detects and tracks 21 hand landmarks.
3. The system analyzes landmark positions to identify gestures.
4. The gesture is classified as Rock, Paper, or Scissors.
5. The computer generates a random move.
6. The winner is determined based on game rules.
7. Scores are updated and displayed instantly.

📂 Project Structure

airockpaperscissor/
│
├── main.py
├── hand_detector.py
├── gesture_classifier.py
├── game_logic.py
├── score_manager.py
├── timer.py
├── sounds/
├── assets/
└── README.md

⚙️ Installation

Clone the Repository

git clone https://github.com/Vaishnavi6304/airockpaperscissor.git
cd airockpaperscissor

Install Dependencies

pip install opencv-python mediapipe numpy pygame

Run the Application

python main.py

🎥 Demo

Watch the project in action through the demo video showcasing:

- Hand detection
- Gesture recognition
- Real-time gameplay
- Score updates
- Interactive AI responses

📚 Learning Outcomes

Through this project, I gained hands-on experience in:

- Computer Vision
- Gesture Recognition
- Real-Time AI Applications
- MediaPipe Framework
- OpenCV Development
- Python Programming
- Object-Oriented Design

🌟 Future Enhancements

- Multiplayer mode
- Difficulty levels
- Gesture customization
- Performance analytics
- Web-based version
- Deep Learning-based gesture recognition

🤝 Contributing

Contributions, suggestions, and feedback are welcome. Feel free to fork the repository and submit a pull request.

📜 License

This project is created for educational and learning purposes.

👩‍💻 Author

Vaishnavi

If you found this project interesting, don't forget to ⭐ the repository!
