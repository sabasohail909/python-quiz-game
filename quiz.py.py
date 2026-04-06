import random

questions = {"Which part of the plant makes food?":["a) Root", "b) Stem", "c) Flower", "d) Leaf"],
             "How many continents are there in the world?":["a) 5", "b) 6", "c) 7", "d) 8"],
             "Which is the largest animal on Earth?":["a) Elephant", "b) Blue Whale", "c) Giraffe", "d) Shark"]}

anskey = ["d", "c", "b"]

score = 0

l = list(zip(questions.items(),anskey))

for _ in range(len(l)):
    r = random.choice(l)
    l.remove(r)
    (question, options), answer = r

    print("\n"+question)
    for opt in options:
        print(opt)

    i = input("Enter correct answer: ").lower()

    if i == answer:
        score += 1
        print(f"Right! Your score is {score}")
        

    else:
        print(f"Wrong! Correct answer is {answer} \n Your score is {score}")

print(f"Your total score is {score}")


