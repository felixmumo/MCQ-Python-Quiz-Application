#sample mcq python quiz system
print ("Welcome to the Python Quiz!")
score = 0
questions = [
    {
        "question": "What is the output of print(2 ** 3)?",
        "options": ["5", "6", "8", "9"],
        "answer": "8"
    },  
    {
        "question": "Which of the following is a mutable data type in Python?",
        "options": ["Tuple", "String", "List", "Integer"],
        "answer": "List"
    },
    {
        "question": "What does the 'len()' function do in Python?",
        "options": ["Returns the length of an object", "Converts a value to an integer", "Prints output to the console", "Creates a new list"],
        "answer": "Returns the length of an object"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "def", "function", "define"],
        "answer": "def"
    },
    {
        "question": "What is the correct file extension for Python files?",
        "options": [".pyth", ".pt", ".pyt", ".py"],
        "answer": ".py"
    }
]   
for q in questions:
    print("\n" + q["question"])
    for i, option in enumerate(q["options"], 1):
        print(f"{i}. {option}")
    answer = input("Please enter the number of your answer: ")
    if q["options"][int(answer) - 1] == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The correct answer is: {q['answer']}")   
print(f"\nYour final score is: {score} out of {len(questions)}")
