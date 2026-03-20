from mastermind.game import Mastermind

def select_difficulty():
    """Allows the player to select a difficulty level before starting the game."""
    print("\n🔹 Select Difficulty Level:")
    print("1. Easy    (4-digit code, 10 attempts)")
    print("2. Medium  (6-digit code, 8 attempts)")
    print("3. Hard    (8-digit code, 6 attempts)")

    choice = input("Enter your choice (1/2/3): ").strip()

    if choice == "1":
        return 4, 6, 10  # Easy: 4-digit code, numbers 1-6, 10 attempts
    elif choice == "2":
        return 6, 8, 8   # Medium: 6-digit code, numbers 1-8, 8 attempts
    elif choice == "3":
        return 8, 8, 6   # Hard: 8-digit code, numbers 1-8, 6 attempts
    else:
        print("⚠️ Invalid choice! Defaulting to Easy mode.")
        return 4, 6, 10  # Default to Easy mode

if __name__ == "__main__":
    # Get difficulty settings
    code_length, max_digit, max_attempts = select_difficulty()
    
    # Start the game with selected difficulty
    game = Mastermind(code_length, max_digit, max_attempts)
    game.play()