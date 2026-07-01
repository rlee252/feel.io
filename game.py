import random
import json

def load_emotions():
    with open("emotions.json", "r") as f:
        return json.load(f)

def get_random_emotion():
    return random.choice(load_emotions())


class EmotionGame:
    def __init__(self, emotion):
        self.emotion = emotion
        self.attempts_left = 5
        self.is_won = False

    def check_guess(self, guess):
        if guess.lower().strip() == self.emotion["emotion"]:
            self.is_won = True
            return True

        self.attempts_left -= 1
        return False

    def is_over(self):
        return self.is_won or self.attempts_left <= 0

    def get_hints(self):
        hints = []

        # Always show the first hint
        hints.append(self.emotion["definition"])

        wrong_guesses = 5 - self.attempts_left

        if wrong_guesses >= 1:
            hints.append( "related words: " + ", ".join(self.emotion["related_words"]))
        # if wrong_guesses >= 2:
        #     hints.append(
        #         "Symptoms: " +
        #         ", ".join(self.emotion["symptoms"][:2])
        #     )

        # if wrong_guesses >= 3:
        #     hints.append(
        #         "Related emotions: " +
        #         ", ".join(self.emotion["related_emotions"])
        #     )

        # if wrong_guesses >= 4:
        #     hints.append(
        #         f"Starts with '{self.emotion['emotion'][0].upper()}'"
            # )

        return hints