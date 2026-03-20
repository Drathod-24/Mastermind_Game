from mastermind.board import Board
from mastermind.player import Player
from mastermind.utils import calculate_score, give_hint
from colorama import Fore, Style, init

init(autoreset=True)

class Mastermind:
    def __init__(self, code_length=4, max_digit=6, max_attempts=10):
        """Initializes the game with difficulty settings."""
        self.board = Board(code_length, max_digit)
        self.player = Player(code_length, max_digit)
        self.max_attempts = max_attempts
        self.attempts = 0

    def play(self):
        print("\n🎮 Welcome to Mastermind!")
        print(f"🔢 Secret code has {self.board.code_length} digits. You have {self.max_attempts} attempts.")

        while self.attempts < self.max_attempts:
            self.attempts += 1
            print(f"\nAttempt {self.attempts}/{self.max_attempts}")
            
            guess = self.player.get_guess()
            correct_positions, correct_digits = self.board.check_guess(guess)

            print(Fore.GREEN + f"Correct Positions: {correct_positions}" + Style.RESET_ALL)
            print(Fore.YELLOW + f"Correct Digits (Wrong Place): {correct_digits}" + Style.RESET_ALL)

            if correct_positions == self.board.code_length:
                score = calculate_score(self.max_attempts - self.attempts, self.board.code_length)
                print(Fore.CYAN + "🎉 Congratulations! You cracked the code!" + Style.RESET_ALL)
                print(f"🏆 Your Score: {score} 🏆")
                return

            if self.attempts % 3 == 0:  # Provide a hint every 3 attempts
                give_hint(self.board.secret_code, self.attempts)
        
        print(f"❌ Game Over! The secret code was: {''.join(self.board.secret_code)}")
