from random import randint
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

class Mastermind:
    def __init__(self, code_length=4, max_digit=6, max_attempts=10):
        """
        Initialize the Mastermind game with default settings:
        - code_length: Number of digits in the secret code (4)
        - max_digit: The highest digit allowed (6)
        - max_attempts: How many guesses the player gets (10)
        """
        self.code_length = code_length
        self.max_digit = max_digit
        self.max_attempts = max_attempts
        self.secret_code = self.generate_code()

    def generate_code(self):
        """
        Generate a random secret code as a list of strings (digits).
        Each digit is between 1 and max_digit (inclusive).
        """
        return [str(randint(1, self.max_digit)) for _ in range(self.code_length)]

    def get_guess(self):
        """
        Prompt the user for a valid guess and return it as a list of characters.
        Ensures the guess is the correct length and within the allowed digit range.
        """
        while True:
            guess = input(f"Enter your guess (a {self.code_length}-digit number using digits 1-{self.max_digit}): ")
            # Basic validation
            if len(guess) != self.code_length or not guess.isdigit():
                print("Invalid guess. Please make sure it's the right length and only digits.")
                continue
            # Check if each digit is within the allowed range
            if any(d not in [str(i) for i in range(1, self.max_digit+1)] for d in guess):
                print(f"Your guess contains digits outside the range 1-{self.max_digit}. Try again.")
                continue
            
            return list(guess)

    def check_guess(self, guess):
        """
        Compare the guess to the secret code and return:
          - correct_positions: How many digits match exactly in both value and position.
          - correct_digits: How many digits are correct but in the wrong position.
        """
        correct_positions = 0
        # We make copies so we can remove matched digits without affecting the original
        secret_copy = self.secret_code.copy()
        guess_copy = guess.copy()
        
        # First pass: count digits in the correct position
        for i in range(self.code_length):
            if guess[i] == secret_copy[i]:
                correct_positions += 1
                secret_copy[i] = None  # Remove matched digit from secret
                guess_copy[i] = None   # Remove matched digit from guess
        
        # Remove all None entries for the second pass
        secret_filtered = [d for d in secret_copy if d is not None]
        guess_filtered = [d for d in guess_copy if d is not None]
        
        # Second pass: count correct digits in the wrong position
        correct_digits = 0
        for d in guess_filtered:
            if d in secret_filtered:
                correct_digits += 1
                secret_filtered.remove(d)
        
        return correct_positions, correct_digits

    def play(self):
        """
        The main game loop: asks for guesses up to max_attempts, checks them,
        and provides feedback until the code is cracked or attempts run out.
        """
        print("Welcome to Mastermind!")
        # (Optional) Reveal the secret code for debugging:
        # print("DEBUG: Secret code is:", "".join(self.secret_code))
        
        for attempt in range(1, self.max_attempts + 1):
            print(f"\nAttempt {attempt} of {self.max_attempts}")
            guess = self.get_guess()
            correct_positions, correct_digits = self.check_guess(guess)
            
            print(f"{Fore.GREEN}Correct positions: {correct_positions}{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Correct digits (wrong position): {correct_digits}{Style.RESET_ALL}")
            
            if correct_positions == self.code_length:
                print(f"{Fore.CYAN}Congratulations! You've cracked the secret code!{Style.RESET_ALL}")
                return
        
        # If we exit the loop, the player has used all attempts
        print(f"Sorry, you've used all attempts. The secret code was: {''.join(self.secret_code)}.")

if __name__ == "__main__":
    # Create a Mastermind instance with default settings
    game = Mastermind()
    game.play()