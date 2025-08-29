import random

MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLS = 3

SYMBOL_COUNTS = {"A": 2, "B": 4, "C": 6, "D": 8}
SYMBOL_VALUES = {"A": 5, "B": 4, "C": 3, "D": 2}

def check_winnings(columns, lines_bet, bet_per_line, symbol_values):
    winnings = 0
    winning_lines = []
    for line in range(lines_bet):
        line_symbols = [col[line] for col in columns]
        if all(symbol == line_symbols[0] for symbol in line_symbols):
            multiplier = random.choice([1, 2, 3])
            win_amount = symbol_values[line_symbols[0]] * bet_per_line * multiplier
            winnings += win_amount
            winning_lines.append((line + 1, multiplier))
    return winnings, winning_lines

def spin_slot_machine(rows, cols, symbols):
    all_symbols = [s for s, count in symbols.items() for _ in range(count)]
    return [[random.choice(all_symbols) for _ in range(rows)] for _ in range(cols)]

def display_slot_machine(columns):
    print("\n--- SLOT MACHINE ---")
    for row in range(len(columns[0])):
        print(" | ".join(col[row] for col in columns))
    print("-------------------\n")

def get_positive_int(prompt, min_value=1, max_value=None):
    while True:
        value = input(prompt)
        if value.isdigit():
            value = int(value)
            if value >= min_value and (max_value is None or value <= max_value):
                return value
        print(f"Enter a number between {min_value}" + (f" and {max_value}" if max_value else "") + ".")

def play_round(balance):
    lines = get_positive_int(f"Enter the number of lines to bet on (1-{MAX_LINES}): ", 1, MAX_LINES)
    bet = get_positive_int(f"Enter your bet per line (${MIN_BET}-${MAX_BET}): ", MIN_BET, MAX_BET)
    
    total_bet = bet * lines
    if total_bet > balance:
        print(f"Insufficient balance. Current balance: ${balance}")
        return 0

    print(f"\nBetting ${bet} on {lines} line(s). Total bet: ${total_bet}\n")

    slots = spin_slot_machine(ROWS, COLS, SYMBOL_COUNTS)
    display_slot_machine(slots)

    winnings, winning_lines = check_winnings(slots, lines, bet, SYMBOL_VALUES)
    if winning_lines:
        for line, multiplier in winning_lines:
            print(f"Line {line} WON with a x{multiplier} multiplier!")
        print(f"Total winnings: ${winnings}\n")
    else:
        print("No winning lines this round.\n")

    return winnings - total_bet

def main():
    balance = get_positive_int("How much would you like to deposit? $")
    while balance > 0:
        print(f"Current balance: ${balance}")
        if input("Press Enter to play (q to quit): ").lower() == "q":
            break
        balance += play_round(balance)
    print(f"You left with ${balance}")

if __name__ == "__main__":
    main()