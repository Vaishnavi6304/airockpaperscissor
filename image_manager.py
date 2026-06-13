import cv2

class ImageManager:

    def __init__(self):

        self.rock = cv2.imread("images/rock.png")
        self.paper = cv2.imread("images/paper.png")
        self.scissors = cv2.imread("images/scissors.png")

        self.rock = cv2.resize(self.rock, (150, 150))
        self.paper = cv2.resize(self.paper, (150, 150))
        self.scissors = cv2.resize(self.scissors, (150, 150))

    def get_image(self, gesture):

        if gesture == "Rock":
            return self.rock

        elif gesture == "Paper":
            return self.paper

        elif gesture == "Scissors":
            return self.scissors

        return None


