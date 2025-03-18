class Player:
    def __init__(self, code_length, max_digit):
        self.code_length = code_length
        self.max_digit = max_digit

    def get_guess(self):
        while True:
            guess = input(f"Enter your {self.code_length}-digit guess (digits 1-{self.max_digit}): ")
            if len(guess) == self.code_length and guess.isdigit() and all(1 <= int(d) <= self.max_digit for d in guess):
                return list(guess)
            print("Invalid guess! Please enter the correct number of digits within the allowed range.")
