

import random
from state import GameState
from tools import validate_move, resolve_round, update_game_state

BOT_MOVES = ["rock", "paper", "scissors", "bomb"]

def explain_rules():
    print(
        "Rules:\n"
        "1. Best of 3 rounds\n"
        "2. Moves: rock, paper, scissors, bomb\n"
        "3. Bomb can be used once\n"
        "4. Bomb beats everything\n"
        "5. Invalid move wastes round\n"
    )

def main():
    state = GameState()
    explain_rules()

    while state.round <= 3:
        print(f"\nRound {state.round}")
        user_input = input("Your move: ")

        valid, result = validate_move(user_input, state.user_bomb_used)
        bot_move = random.choice(BOT_MOVES)

        if not valid:
            print("Invalid move. Round wasted.")
            state.round += 1
            continue

        winner = resolve_round(result, bot_move)
        update_game_state(state, result, bot_move, winner)

        print(f"You played: {result}")
        print(f"Bot played: {bot_move}")
        print(f"Round winner: {winner}")

    print("\nFinal Result:")
    print(f"User: {state.user_score} | Bot: {state.bot_score}")

    if state.user_score > state.bot_score:
        print("🎉 You win!")
    elif state.bot_score > state.user_score:
        print("🤖 Bot wins!")
    else:
        print("🤝 Draw!")

if __name__ == "__main__":
    main()
