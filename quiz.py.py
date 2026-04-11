import random

questions = [["Which part of the plant makes food?","a) Root", "b) Stem", "c) Flower", "d) Leaf", "d"],
            ["How many continents are there in the world?", "a) 5", "b) 6", "c) 7", "d) 8", "c"],
             ["Which is the largest animal on Earth?", "a) Elephant", "b) Blue Whale", "c) Giraffe", "d) Shark", "b"]]

score = 0

for x in range(len(questions)):
    question = random.choice(questions)
    questions.remove(question)
    for num in range(5):
        print(question[num])
        
    i = input("\nEnter correct option from a, b, c, d or q to quit: ").lower()

    if i == question[-1]:
        score += 1
        print("yes")
        print(f"your score is {score}\n")


    elif i == "q":
        break

    else:
        print("no\n")

print(f"\nYour total score is {score}")
