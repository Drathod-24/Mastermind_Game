def calculate_score(attempts_left, code_length):
    """Calculate score based on attempts remaining and code length."""
    return (attempts_left * 10) + (code_length * 5)

def give_hint(secret_code, attempts_made):
    """Provide a hint every 3 attempts by revealing one digit's position."""
    if attempts_made % 3 == 0:
        hint_index = attempts_made % len(secret_code)
        print(f"Hint: The digit at position {hint_index + 1} is {secret_code[hint_index]}")