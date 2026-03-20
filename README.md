🎯 Mastermind Game (Python)

This is a Python-based Mastermind game, where players attempt to guess a randomly generated secret code within a limited number of attempts. The game provides feedback on correct digits and their positions, as well as hints every few attempts to assist the player. A **scoring system** rewards players based on their performance.

---

📌 Features

✅ Random Secret Code Generation – A new secret code is generated for each game.  
✅ User Input Validation – Ensures the player enters a valid guess.  
✅ Feedback System – Provides hints on correct and misplaced digits.  
✅ Hint System – Reveals a digit in the secret code after every 3 failed attempts.  
✅ Scoring System – Awards points based on attempts left and code difficulty.  
✅ Modular Code Structure – Organized using Python modules for better readability and scalability.  
✅ Colorized Output – Uses Colorama to enhance terminal output.  

🚀 How to Play
    1. Run the game: python main.py
    2. Select your difficulty level (Easy, Medium, Hard).
    3. Enter your guess (matching the required code length).
    4. The game will provide feedback:
    5. ✅ Green output = Correct digits in the correct position.
    6. 🔶 Yellow output = Correct digits in the wrong position.
    7. If you don't guess correctly within 3 attempts, you'll receive a hint (one digit will be revealed).
    Keep guessing until:
    8. You win (guess the entire code correctly).
    9. You lose (run out of attempts).
    10. If you win, your score will be displayed based on the number of attempts remaining.

🏆 Scoring System:

Your score is calculated as follows:
    Score = (Remaining Attempts * 10) + (Code Length * 5)
- More remaining attempts = higher score.
- Longer code length = higher base score.

If you win, your final score will be displayed at the end.

