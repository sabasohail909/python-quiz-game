import random

questions = [["Which part of the plant makes food?","a) Root", "b) Stem", "c) Flower", "d) Leaf", "d"],
            ["How many continents are there in the world?", "a) 5", "b) 6", "c) 7", "d) 8", "c"],
             ["Which is the largest animal on Earth?", "a) Elephant", "b) Blue Whale", "c) Giraffe", "d) Shark", "b"]]

score = 0

random.shuffle(questions)


for question in questions:
    print("\n"+"-" * 50)
    for item in question[:-1]:
        print(item)
        
    i = input("\nEnter correct option from a, b, c, d or q to quit: ").lower()

    if i == "q":
        break

    elif i == question[-1]:
        score += 1
        print("Yes")
        print(f"your score is {score}\n")

    else:
        print(f"No, Correct answer is {question[-1]}\n")

print(f"\nYour total score is {score}")
