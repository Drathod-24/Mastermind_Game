import random

class Board:
    def __init__(self, code_length=4, max_digit=6):
        self.code_length = code_length
        self.max_digit = max_digit
        self.secret_code = self.generate_code()

    def generate_code(self):
        return [str(random.randint(1, self.max_digit)) for _ in range(self.code_length)]

    def check_guess(self, guess):
        correct_positions = sum(1 for i in range(self.code_length) if guess[i] == self.secret_code[i])
        secret_copy = self.secret_code.copy()
        guess_copy = guess.copy()

        # Remove matched digits
        for i in range(self.code_length - 1, -1, -1):
            if guess_copy[i] == secret_copy[i]:
                del guess_copy[i]
                del secret_copy[i]

        correct_digits = sum(1 for digit in guess_copy if digit in secret_copy)
        return correct_positions, correct_digits
