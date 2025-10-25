import random

def play():
    print("🎮 Welcome to Rock, Paper, Scissors!")
    print("Type 'exit' anytime to quit.\n")

    choices = ['rock', 'paper', 'scissors']

    while True:
        user_choice = input("Enter your choice (rock/paper/scissors): ").lower()
        if user_choice == 'exit':
            print("👋 Thanks for playing! Goodbye!")
            break
        if user_choice not in choices:
            print("❌ Invalid choice! Please choose rock, paper, or scissors.\n")
            continue

        computer_choice = random.choice(choices)
        print(f"\n🧠 Computer chose: {computer_choice}")

        if user_choice == computer_choice:
            print("🤝 It's a tie!\n")
        elif (
            (user_choice == 'rock' and computer_choice == 'scissors') or
            (user_choice == 'paper' and computer_choice == 'rock') or
            (user_choice == 'scissors' and computer_choice == 'paper')
        ):
            print("✅ You win!\n")
        else:
            print("💻 Computer wins!\n")

        again = input("Play again? (yes/no): ").lower()
        if again != 'yes':
            print("👋 Thanks for playing! See you next time!")
            break
        print()

if __name__ == "__main__":
    play()
