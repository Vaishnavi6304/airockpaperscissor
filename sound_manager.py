import winsound

class SoundManager:

    def play_win(self):
        winsound.PlaySound(
            "sounds/win.wav",
            winsound.SND_ASYNC
        )

    def play_lose(self):
        winsound.PlaySound(
            "sounds/lose.wav",
            winsound.SND_ASYNC
        )

    def play_draw(self):
        winsound.PlaySound(
            "sounds/draw.wav",
            winsound.SND_ASYNC
        )

    def play_click(self):
        winsound.PlaySound(
            "sounds/click.wav",
            winsound.SND_ASYNC
        )