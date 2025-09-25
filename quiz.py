questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A) Paris", "B) London", "C) Rome", "D) Madrid"],
        "answer": "A"
    },
    {
        "question": "Which language is primarily used for web development?",
        "options": ["A) Python", "B) Java", "C) JavaScript", "D) C++"],
        "answer": "C"
    },
    {
        "question": "Who developed the theory of relativity?",
        "options": ["A) Newton", "B) Einstein", "C) Tesla", "D) Galileo"],
        "answer": "B"
    },
]

score = 0

print("Welcome to the Quiz Game!\n")

for i, q in enumerate(questions, 1):
    print(f"Q{i}: {q['question']}")
    for option in q["options"]:
        print(option)
    answer = input("Your answer (A/B/C/D): ").upper()

    if answer == q["answer"]:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong! Correct answer was {q['answer']}\n")

print(f"Game Over! You scored {score}/{len(questions)}.")
