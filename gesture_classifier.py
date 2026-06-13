class GestureClassifier:

    def count_fingers(self, landmarks):

        fingers = 0

        tip_ids = [8, 12, 16, 20]

        for tip in tip_ids:
            if landmarks[tip][2] < landmarks[tip - 2][2]:
                fingers += 1

        return fingers

    def detect_gesture(self, landmarks):

        fingers = self.count_fingers(landmarks)

        if fingers == 0:
            return "Rock"

        elif fingers == 2:
            return "Scissors"

        elif fingers >= 4:
            return "Paper"

        else:
            return "Unknown"