import random
def math_quiz_game():
    num1=random.randint(1,10)
    num2=random.randint(1,10)
    correct_answer=num1+num2
    print(f"what is{num1}+{num2}?")
    guess=int(input("your answer:"))
    if guess == correct_answer:
        print("correct!well done")
    else:
        print(f"oops! the correct answer is {correct_answer}")
def color_guessing_game():
    colors=["red","blue","green","yellow"]
    chosen_color=random.choice(colors)
print(f"guess the color from:{',',join(color)}")
guess=input("your guess:").lower()
    if guess==chosen_color:
     print(f"your guessd it right!")
    else:
      print(f"oops the correct color was{chosen_color}")
def play_game():
    print("1.math quiz game")
    print("2.color guessing game")
    choice=int(input("pich a game(1or2):"))
    if choice==1:
        math_quiz_game()
    elif choice==2:
        color_guessing_game()       
    else:
        print("invalid choice")
        again=input("do you want to play again?(yes/no):").lower() 
    if again=="yes":
            play_game(
    else:
          print("good bye!")

play_game()        
            )   