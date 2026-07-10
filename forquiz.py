score = 0

def check_answer(user_answer, correct_answer):
    global score

    if user_answer == correct_answer:
        print("You Got 2 Points")
        score = score + 2
    else:
        print("Wrong Answer")


questions = [
        ("Which function is used to display output in Python?\nA. print()\nB. input()\nC. output()\n", "A"),

    ("Which symbol is used for comments in Python?\nA. //\nB. #\nC. <!-- -->\n", "B"),

    ("What is the value of x after this code?\nx = 5\nx = 10\nA. 5\nB. Error\nC. 10\n", "C"),

    ("Which data type stores True or False values?\nA. bool\nB. str\nC. int\n", "A"),

    ("Which keyword is used to define a function?\nA. function\nB. def\nC. define\n", "B"),

    ("What will this create?\nname = 'Hamza'\nA. Integer variable\nB. Float variable\nC. String variable\n", "C"),

    ("Which of these is a valid integer variable?\nA. age = 25\nB. age = '25'\nC. age = 25.5\n", "A"),

    ("Which operator is used to compare two values?\nA. =\nB. ==\nC. +=\n", "B"),

    ("What will type(10) return?\nA. float\nB. str\nC. int\n", "C"),

    ("Which one is a floating-point number?\nA. 100\nB. 10.5\nC. '10.5'\n", "B"),

    ("Can Python variables store different data types?\nA. Yes\nB. No\nC. Only numbers\n", "A"),

    ("Which variable name is NOT valid in Python?\nA. user_name\nB. class\nC. user1\n", "B"),

    ("What will x = None store?\nA. Nothing value\nB. A string\nC. A number\n", "A"),

    ("Which function is used to take input from a user?\nA. get()\nB. scan()\nC. input()\n", "C"),

    ("What is the output of this code?\nx = 5\nprint(x)\nA. x\nB. 5\nC. Error\n", "B"),
]


print("=" * 40)
print("🐍 PYTHON VARIABLE QUIZ 🐍")
print("=" * 40)

for number, (question, answer) in enumerate(questions, start=1):
    print(f"\n📌 Question {number}")
    print("-" * 40)

    user_answer = input(question + "\n\n👉 Enter your answer: ").upper()

    check_answer(user_answer, answer)


print("\n" + "=" * 40)
print("🏆 QUIZ COMPLETED 🏆")
print("=" * 40)
print(f"Your Final Score: {score}/{len(questions)*2}")

percentage = (score / (len(questions)*2)) * 100

print(f"Percentage: {percentage}%")

if percentage == 100:
    print("🌟 Perfect Score! Excellent Work!")
elif percentage >= 60:
    print("👍 Good Job! Keep Practicing!")
else:
    print("📚 Keep Learning, You Will Improve!")