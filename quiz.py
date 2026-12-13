
print("WELCOME TO THE PYTHON QUIZ!")

score = 0

questions = [
    {
        "question": "What does CPU stand for?",
        "options": ["A. Central Processing Unit",
                    "B. Computer Personal Unit",
                    "C. Central Program Utility"],
        "answer": "A"
    },
    {
        "question": "Which language is used for web styling?",
        "options": ["A. Python", "B. CSS", "C. SQL"],
        "answer": "B"
    },
    {
        "question": "Which device is used to type?",
        "options": ["A. Monitor", "B. Mouse", "C. Keyboard"],
        "answer": "C"
    }
]

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    answer = input("Enter your answer: ").upper()

    if answer == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Incorrect!")

print("\nQuiz Completed!")
print("Your Score:", score, "/", len(questions))
