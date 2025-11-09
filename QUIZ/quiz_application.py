def run_quiz():
    questions = [
        {
            "question": "1. What is the capital of France?",
            "options": {"A": "Paris", "B": "London", "C": "Berlin", "D": "Rome"},
            "answer": "A"
        },
        {
            "question": "2. Which planet is known as the Red Planet?",
            "options": {"A": "Earth", "B": "Mars", "C": "Jupiter", "D": "Venus"},
            "answer": "B"
        },
        {
            "question": "3. Who developed the Python programming language?",
            "options": {"A": "James Gosling", "B": "Guido van Rossum", "C": "Dennis Ritchie", "D": "Bjarne Stroustrup"},
            "answer": "B"
        },
        {
            "question": "4. What is the chemical symbol for water?",
            "options": {"A": "CO2", "B": "O2", "C": "H2O", "D": "NaCl"},
            "answer": "C"
        },
        {
            "question": "5. Which data structure uses FIFO (First In First Out)?",
            "options": {"A": "Stack", "B": "Queue", "C": "List", "D": "Tree"},
            "answer": "B"
        },
        {
            "question": "6. Who is known as the Father of Computers?",
            "options": {"A": "Alan Turing", "B": "Charles Babbage", "C": "Bill Gates", "D": "Steve Jobs"},
            "answer": "B"
        },
        {
            "question": "7. Which of the following is not a programming language?",
            "options": {"A": "Python", "B": "Java", "C": "HTML", "D": "C++"},
            "answer": "C"
        }
    ]

    score = 0  # Total score
    correct_count = 0

    # Loop through each question
    for q in questions:
        print(q["question"])
        options = q["options"]
        for key in ["A", "B", "C", "D"]:
            print(key+"." +options[key])
        user_answer = input("Enter your answer (A/B/C/D): ").upper()
        if user_answer == q["answer"]:
            print("Correct!\n")
            score += 1
            correct_count += 1
        else:
            print(f"Wrong! Correct answer is: {q['answer']}\n")
            score -= 0.25
    total_questions = len(questions)
    percentage = (correct_count / total_questions) * 100
    print("Total Questions:", total_questions)
    print("Correct Answers:", correct_count)
    print("Final Score:", round(score, 2))
    print("Percentage:", round(percentage, 2), "%")

    ptr=open("quiz_results.txt","w")
    ptr.write("Total Questions:")
    ptr.write(str(total_questions))
    ptr.write("\n")
    ptr.write("Correct Answers:")
    ptr.write(str(correct_count))
    ptr.write("\n")
    ptr.write("final score")
    ptr.write(str(round(score, 2)))
    ptr.write("\n")
    ptr.write("Percentage:")
    ptr.write(str(round(percentage, 2)))
    ptr.write("\n")
    ptr.close()
    print("Quiz Results stored successfully")

run_quiz()



