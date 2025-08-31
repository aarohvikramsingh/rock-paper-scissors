import random

# Choices with emojis
choices = {
    "rock": "✊",
    "paper": "✋",
    "scissors": "✌"
}

def get_computer_choice():
    return random.choice(list(choices.keys()))

def get_winner(player, computer):
    if player == computer:
        return "draw"
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        return "player"
    else:
        return "computer"

def main():
    print("🎮 Welcome to Rock, Paper, Scissors!")
    
    # Best of N setup
    while True:
        try:
            rounds_to_win = int(input("Play best of (3, 5, or 7): "))
            if rounds_to_win in [3, 5, 7]:
                break
            else:
                print("❌ Choose only 3, 5, or 7.")
        except ValueError:
            print("❌ Please enter a number.")

    player_score = 0
    computer_score = 0
    history = []  # to store moves
    win_streak = 0
    
    # Play until someone wins majority
    while player_score < (rounds_to_win // 2 + 1) and computer_score < (rounds_to_win // 2 + 1):
        player_choice = input("Enter rock, paper, or scissors: ").lower()
        
        if player_choice not in choices:
            print("❌ Invalid choice, try again.\n")
            continue
        
        computer_choice = get_computer_choice()
        print(f"You: {choices[player_choice]}  VS  Computer: {choices[computer_choice]}")
        
        winner = get_winner(player_choice, computer_choice)
        history.append((player_choice, computer_choice, winner))
        
        if winner == "draw":
            print("🤝 It's a draw!\n")
            win_streak = 0
        elif winner == "player":
            print("✅ You win this round!\n")
            player_score += 1
            win_streak += 1
        else:
            print("💻 Computer wins this round!\n")
            computer_score += 1
            win_streak = 0
        
        if win_streak >= 2:
            print(f"🔥 You're on a {win_streak}-win streak!\n")
        
        print(f"Score -> You: {player_score}, Computer: {computer_score}\n")
    
    # Final result
    print("🏁 Game Over!")
    if player_score > computer_score:
        print(f"🎉 You WON the match! Final Score: {player_score} - {computer_score}")
    else:
        print(f"💻 Computer WON the match! Final Score: {computer_score} - {player_score}")
    
    # Show move history
    print("\n📜 Match History:")
    for i, (p, c, w) in enumerate(history, 1):
        result = "Draw" if w == "draw" else ("You" if w == "player" else "Computer")
        print(f"Round {i}: You {choices[p]} vs {choices[c]} Computer -> {result}")

if __name__ == "__main__":
    main()