from random import randint
from colorama import init, Fore, Style

init(autoreset=True)

User = input(Fore.CYAN + Style.BRIGHT + "What is your name? " + Style.RESET_ALL)

while True:
    QT = input(Fore.YELLOW + f"Hello, {User}! Pick Between These Two Games: " + Fore.CYAN + "(Mind Game)" + Fore.YELLOW + " Or " + Fore.MAGENTA + "(Multiplication Table): " + Style.RESET_ALL)
    while QT != "Mind Game" and QT != "Multiplication Table":
        QT = input(Fore.RED + "Please Pick Between These Two Games: (Mind Game) Or (Multiplication Table)! " + Style.RESET_ALL)

    if QT == "Multiplication Table":
        print(Fore.MAGENTA + Style.BRIGHT + f"\n--- Welcome to the Multiplication Table Game, {User}! ---")
        Score = 0
        Level = 1
        A = randint(0, 10)
        B = randint(0, 10)
        print(Fore.CYAN + "How many tries do you want to have?")
        T = int(input(Style.RESET_ALL))
        for i in range(T):
            print(Fore.YELLOW + f"What is {A} x {B} ?")
            Answer = int(input(Style.RESET_ALL))
            if Answer == A * B:
                print(Fore.GREEN + Style.BRIGHT + "Correct!")
                Score += 1
                Level += 1
                A = randint(0, 10)
                B = randint(0, 10)
            else:
                print(Fore.RED + f"Incorrect! The answer was {A * B}")
                A = randint(0, 10)
                B = randint(0, 10)
        print(Fore.CYAN + Style.BRIGHT + f"\nYour score is {Score} out of {T}")
        print(Fore.CYAN + Style.BRIGHT + f"You reached level {Level}\n")

    elif QT == "Mind Game":
        print(Fore.CYAN + Style.BRIGHT + f"\n--- Welcome to the Mind Game, {User}! ---")
        print(Fore.WHITE + "I will think of a number between 1 and 20, and you have to guess it.")
        N = randint(1, 20)
        Attempts = 0
        while True:
            guess = int(input(Fore.CYAN + "Enter your guess: " + Style.RESET_ALL))
            Attempts += 1
            if guess < N and guess + 1 != N and guess != 6 and guess != 7 and guess != 67 and guess != 69:
                print(Fore.BLUE + "Too low! Try again.")
            elif guess + 1 == N:
                print(Fore.YELLOW + Style.BRIGHT + "You're very close! Try again.")
            elif guess > N and guess - 1 != N and guess != 6 and guess != 7 and guess != 67 and guess != 69:
                print(Fore.RED + "Too high! Try again.")
            elif guess - 1 == N:
                print(Fore.YELLOW + Style.BRIGHT + "You're very close! Try again.")
            elif guess == 6 and N == 6:
                print(Fore.MAGENTA + "I get that's your favorite number.. but guess what?")
                print(Fore.GREEN + Style.BRIGHT + "You guessed it right! The number was 6!\n")
                break
            elif guess == 6:
                print(Fore.MAGENTA + "I get that's your favorite number though it's wrong, Try again!")
            elif guess == 7 and N == 7:
                print(Fore.MAGENTA + "I get that's my favorite number.. but guess what?")
                print(Fore.GREEN + Style.BRIGHT + "You guessed it right! The number was 7!, My favorite number!, Thanks!!\n")
                break
            elif guess == 7:
                print(Fore.MAGENTA + "I get that's my favorite number though it's wrong, Try again!(Thanks for yknow that you remember my favorite number!)")
            elif guess == 67:
                print(Fore.YELLOW + "Why'd you pick that number I said between 1 and 20, Unless youre trying to find the secret I mentioned, you're close to one remember that")
            elif guess == 69:
                print(Fore.MAGENTA + Style.BRIGHT + "Interesting You found the secret number.")
                print(Fore.MAGENTA + "I guess here's the reward for finding it")
                print(Fore.GREEN + "01101000 01110100 01110100 01110000 01110011 00111010 00101111 00101111 01100111 01110101 01101110 01110011 00101110 01101100 01101111 01101100 00101111 01110110 01101001 01110110 01101001 01101111 01101100 01100101 01110100 01110100")
                print(Fore.MAGENTA + "I guess you can decode it if you want to, but I won't tell you what it is, I guess it's a secret for you to find out")
            else:
                print(Fore.GREEN + Style.BRIGHT + f"Congratulations! You've guessed the number {N} in {Attempts} attempts, {User}!\n")
                break


    print(Fore.YELLOW + "Do you want to play again? (yes/no)")
    Play_Again = input(Style.RESET_ALL).strip().lower()
    if Play_Again != "yes":
        print(Fore.CYAN + Style.BRIGHT + f"Thanks for playing, {User}!")
        break

input(Fore.WHITE + "\nPress Enter to exit...")
