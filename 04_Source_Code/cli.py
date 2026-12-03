# Generative AI acknowledgement:
# I acknowledge the use of ChatGPT-6 in reviewing of my draft and work

import json
import os

from core import QUESTIONS, get_lessons

def display_lessons():

    lessons = get_lessons()

    while True:
        print("\n====== KIDNEY PHYSIOLOGY LESSONS ======")

        for number, lesson in lessons.items():
            print(number + ". " + lesson["title"])

        print("4. Return to Main Menu")

        choice = input("\nSelect a lesson (1-4): ")

        if choice in lessons:
            print("\n" + lessons[choice]["title"])
            print(lessons[choice]["content"])

        elif choice == "4":
            break

        else:
            print("\nInvalid selection. Please try again.")

def search_topics():

    search_term = input("\nEnter a topic to search: ").strip().lower()

    if not search_term:
        print("\nPlease enter a search term.")
        return

    found = False

    for lesson in get_lessons().values():

        title = lesson["title"]
        content = lesson["content"]

        if search_term in title.lower() or search_term in content.lower():

            print("\n" + title)
            print(content)

            found = True

    if not found:
        print("\nNo matching topic found. Please try another search.")


def take_quiz():

    score = 0
    user_answers = []

    if len(QUESTIONS) < 10:
        print("\nError: The quiz requires at least 10 questions.")
        return

    print("\n========== KIDNEY PHYSIOLOGY QUIZ ==========")

    for question in QUESTIONS[:10]:

        print("\n" + question["question"])

        for option, answer in question["options"].items():
            print(option + ". " + answer)

        user_answer = input("\nEnter your answer (A-D): ").strip().upper()

        while user_answer not in ["A", "B", "C", "D"]:
            print("Invalid answer. Please enter A, B, C or D.")
            user_answer = input("Enter your answer (A-D): ").strip().upper()

        correct_answer = question["answer"]

        if user_answer == correct_answer:
            print("\nCorrect!")
            score += 1
        else:
            print("\nIncorrect.")
            print("Correct answer:", correct_answer)

        print("\nExplanation:")
        print(question["explanation"])

        user_answers.append({
            "question": question["question"],
            "your_answer": user_answer,
            "correct_answer": correct_answer,
            "is_correct": user_answer == correct_answer,
            "explanation": question["explanation"]
        })

    print("\n========== QUIZ RESULT ==========")
    print("Your score:", score, "out of 10")

    result = {
        "score": score,
        "total_questions": 10,
        "answers": user_answers
    }

    result_file = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "latest_result.json"
    )

    with open(result_file, "w") as file:
        json.dump(result, file, indent=4)

    print("\n========== ANSWER REVIEW ==========")

    for number, answer in enumerate(user_answers, start=1):

        print("\nQuestion", number)
        print(answer["question"])
        print("Your answer:", answer["your_answer"])
        print("Correct answer:", answer["correct_answer"])

        if answer["is_correct"]:
            print("Result: Correct")
        else:
            print("Result: Incorrect")

        print("Explanation:", answer["explanation"])

    print("\nYour quiz result has been saved.")

def view_latest_result():

    try:

        result_file = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "latest_result.json"
        )

        with open(result_file, "r") as file:
            result = json.load(file)

        print("\n========== LATEST QUIZ RESULT ==========")
        print("Your score:", result["score"], "out of", result["total_questions"])
        print("========================================")

    except FileNotFoundError:
        print("\nNo quiz result has been saved yet.")

    except (json.JSONDecodeError, KeyError):
        print("\nThe saved quiz result is invalid or corrupted.")

def display_menu():
    print("\n========================================")
    print(" KIDNEY PHYSIOLOGY LEARNING SYSTEM")
    print("========================================")
    print("1. Read Lessons")
    print("2. Search Topics")
    print("3. Take Quiz")
    print("4. View Latest Quiz Result")
    print("5. Exit")
    print("========================================")

def run_text_app():

    while True:
        display_menu()

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            display_lessons()

        elif choice == "2":
            search_topics()

        elif choice == "3":
            take_quiz()

        elif choice == "4":
            view_latest_result()

        elif choice == "5":
            print("\nThank you for using the application.")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    run_text_app()



