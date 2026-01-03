

VALID_MOVES = ["rock", "paper", "scissors", "bomb"]

def validate_move(move: str, bomb_used: bool):
    move = move.lower().strip()

    if move not in VALID_MOVES:
        return False, "Invalid move."

    if move == "bomb" and bomb_used:
        return False, "Bomb already used."

    return True, move


def resolve_round(user_move, bot_move):
    if user_move == bot_move:
        return "draw"

    if user_move == "bomb":
        return "user"
    if bot_move == "bomb":
        return "bot"

    wins = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    return "user" if wins[user_move] == bot_move else "bot"

def update_game_state(state, user_move, bot_move, winner):
    if user_move == "bomb":
        state.user_bomb_used = True
    if bot_move == "bomb":
        state.bot_bomb_used = True

    if winner == "user":
        state.user_score += 1
    elif winner == "bot":
        state.bot_score += 1

    state.history.append({
        "round": state.round,
        "user": user_move,
        "bot": bot_move,
        "winner": winner
    })

    state.round += 1
