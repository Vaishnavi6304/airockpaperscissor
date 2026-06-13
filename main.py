import cv2
import time

from hand_detector import HandDetector
from gesture_classifier import GestureClassifier
from game_logic import GameLogic
from score_manager import ScoreManager
from timer import Timer
from sound_manager import SoundManager
from image_manager import ImageManager

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

cv2.namedWindow(
    "AI Rock Paper Scissors",
    cv2.WINDOW_NORMAL
)

cv2.resizeWindow(
    "AI Rock Paper Scissors",
    1280,
    720
)

detector = HandDetector()
classifier = GestureClassifier()
game = GameLogic()
score = ScoreManager()
timer = Timer()
sound = SoundManager()
image_manager = ImageManager()

round_finished = False

player_choice = ""
computer_choice = ""
result = ""

prev_time = time.time()

while True:

    success, img = cap.read()

    if not success:
        break

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    img, landmarks = detector.detect_hands(img, img_rgb)

    # FPS
    current_time = time.time()
    fps = int(1 / (current_time - prev_time + 0.0001))
    prev_time = current_time

    # Header
    cv2.rectangle(img, (0, 0), (1280, 80), (50, 50, 50), -1)

    cv2.putText(
        img,
        "AI ROCK PAPER SCISSORS",
        (330, 65),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.5,
        (255, 255, 255),
        3
    )

    cv2.putText(
        img,
        f"FPS: {fps}",
        (1200,60),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 255),
        2
    )

    # Countdown
    countdown = timer.get_countdown()

    cv2.putText(
        img,
        countdown,
        (500, 200),
        cv2.FONT_HERSHEY_SIMPLEX,
        3,
        (0, 255, 255),
        4
    )

    # Play Round
    if (
        timer.is_finished()
        and not round_finished
        and score.player_score < 3
        and score.computer_score < 3
    ):

        if len(landmarks) > 0:

            player_choice = classifier.detect_gesture(landmarks)

            if player_choice != "Unknown":

                computer_choice = game.get_computer_choice()

                result = game.get_winner(
                    player_choice,
                    computer_choice
                )

                score.update_score(result)

                if result == "You Win!":
                    sound.play_win()

                elif result == "Computer Wins!":
                    sound.play_lose()

                else:
                    sound.play_draw()

                round_finished = True

    # Player Panel
    cv2.rectangle(
        img,
        (20, 80),
        (420, 320),
        (60, 60, 60),
        -1
    )

    cv2.putText(
        img,
        f"You: {player_choice}",
        (40, 130),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.2,
        (0, 255, 0),
        3
    )

    player_img = image_manager.get_image(player_choice)

    if player_img is not None:
        img[170:320, 50:200] = player_img

    # Computer Panel
    cv2.rectangle(
        img,
        (860, 80),
        (1260, 320),
        (60, 60, 60),
        -1
    )

    cv2.putText(
        img,
        f"Computer: {computer_choice}",
        (900, 130),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.2,
        (255, 0, 0),
        3
    )

    computer_img = image_manager.get_image(computer_choice)

    if computer_img is not None:
        img[170:320, 1030:1180] = computer_img

    # Result
    cv2.putText(
        img,
        result,
        (520, 420),
        cv2.FONT_HERSHEY_SIMPLEX,
        2.2,
        (0, 0, 255),
        3
    )

    # Scores
    cv2.putText(
        img,
        f"Player Score: {score.player_score}",
        (50, 420),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    cv2.putText(
        img,
        f"Computer Score: {score.computer_score}",
        (50, 470),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 0, 0),
        2
    )

    cv2.putText(
        img,
        f"Rounds: {score.rounds_played}",
        (50, 520),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    cv2.putText(
        img,
        f"Win Rate: {score.get_win_rate()}%",
        (50, 570),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    # Controls
    cv2.putText(
        img,
        "N = Next Round",
        (850, 450),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv2.putText(
        img,
        "R = Restart Match",
        (850, 500),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv2.putText(
        img,
        "Q = Quit",
        (850, 550),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    # Champion Screen
    if score.player_score >= 3:

        cv2.rectangle(
            img,
            (50, 120),
            (590, 430),
            (0, 150, 0),
            -1
        )

        cv2.putText(
            img,
            "CHAMPION",
            (150, 220),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.5,
            (255, 255, 255),
            4
        )

        cv2.putText(
            img,
            "YOU WON THE MATCH!",
            (80, 300),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 255, 255),
            3
        )

    elif score.computer_score >= 3:

        cv2.rectangle(
            img,
            (50, 120),
            (590, 430),
            (0, 0, 150),
            -1
        )

        cv2.putText(
            img,
            "GAME OVER",
            (150, 220),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.5,
            (255, 255, 255),
            4
        )

        cv2.putText(
            img,
            "COMPUTER WON!",
            (110, 300),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 255, 255),
            3
        )

    cv2.imshow(
        "AI Rock Paper Scissors",
        img
    )

    key = cv2.waitKey(1)

    if key == ord('n'):

        sound.play_click()

        timer.reset()

        round_finished = False

        player_choice = ""
        computer_choice = ""
        result = ""

    if key == ord('r'):

        sound.play_click()

        score.reset()

        timer.reset()

        round_finished = False

        player_choice = ""
        computer_choice = ""
        result = ""

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()