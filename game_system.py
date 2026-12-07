from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault

cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]

MAX_ATTEMPTS = 3

def print_escape_success():
    print("====================================")
    print(" ESCAPE SUCCESSFUL!")
    print(" You have unlocked the laboratory!")
    print("====================================")
def run_puzzle(puzzle):
    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")
    result = puzzle.check_answer(user_answer)
    if result:
        print(f"\nCorrect! {puzzle.puzzle_name} unlocked.")
    else:
        print("\nIncorrect answer.")
        attempts = puzzle.get_attempts()
        print(f"Incorrect attempts: {attempts}")
        print(f"Remaining attempts: {MAX_ATTEMPTS - attempts}")
        if puzzle.is_locked_out():
            print("SECURITY WARNING: Maximum attempts reached!")
            print("This puzzle is now permanently locked.")
    return result
    
def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
    return None

def view_progress():
    print("\n===== PUZZLE PROGRESS =====")
    first_unsolved_found = False
    number = 1

    for puzzle in escape_puzzles:
        if puzzle.get_status():
            status = "SOLVED"
        elif not first_unsolved_found:
            first_unsolved_found = True
            if puzzle.is_locked_out():
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"
        else:
            status = "LOCKED"

        print(f"{number}. {puzzle.puzzle_name} - {status}")
        number += 1


def view_attempts():
    print("\n===== INCORRECT ATTEMPTS =====")
    total = 0

    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        print(f"{puzzle.puzzle_name}: {attempts}")
        total += attempts

    print("----------------------------")
    print(f"Total Incorrect Attempts: {total}")

def solve_current_puzzle():
    current = get_current_puzzle()

    if current is None:
        print_escape_success()
        return
    
    if current.is_locked_out():
        print("\nSECURITY WARNING: This puzzle is permanently locked.")
        print("You cannot continue.")
        return
    
    result = run_puzzle(current)

    if result:
        if get_current_puzzle() is not None:
            print("The next puzzle is now available!")
        else:
            print_escape_success()
    else:
        print("Returning to the main menu...")