# Generative AI acknowledgement:
# I acknowledge the use of ChatGPT-6 in reviewing of my draft and work

import json
import os
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pyttsx3
import threading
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

        if user_answer == question["answer"]:
            print("Correct!")
            score += 1
        else:
            print("Incorrect.")
            print("Correct answer:", question["answer"])

    print("\n========== QUIZ RESULT ==========")
    print("Your score:", score, "out of 10")

    result = {
        "score": score,
        "total_questions": 10
    }

    result_file = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "latest_result.json"
    )

    with open(result_file, "w") as file:
        json.dump(result, file, indent=4)

    print("Your quiz result has been saved.") 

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


# Voice narration

voice_engine = None
voice_lock = threading.Lock()


def speak_text(text):

    def speak():

        global voice_engine

        with voice_lock:

            try:
                voice_engine = pyttsx3.init()
                voice_engine.setProperty("rate", 150)
                voice_engine.say(text)
                voice_engine.runAndWait()

            except Exception as error:
                print(f"Voice error: {error}")

            finally:
                voice_engine = None

    voice_thread = threading.Thread(
        target=speak,
        daemon=True
    )

    voice_thread.start()

def stop_voice():

    global voice_engine

    if voice_engine is not None:

        try:
            voice_engine.stop()

        except Exception as error:
            print(f"Could not stop voice: {error}")

def gui_read_lessons():

    lesson_window = tk.Toplevel()
    lesson_window.title("Kidney Physiology Lessons")
    lesson_window.geometry("950x700")
    lesson_window.configure(bg="#F4F7FA")

    # Main heading
    heading = tk.Label(
        lesson_window,
        text="KIDNEY PHYSIOLOGY LESSONS",
        font=("Arial", 20, "bold"),
        bg="#F4F7FA",
        fg="#12304A"
    )
    heading.pack(pady=15)

    # Frame for voice controls
    voice_frame = tk.Frame(
        lesson_window,
        bg="#F4F7FA"
    )
    voice_frame.pack(pady=5)

    # Get the three lessons
    lessons = list(get_lessons().values())

    # Create a voice button for each lesson
    for index, lesson in enumerate(lessons):

        tk.Button(
            voice_frame,
            text="Listen: " + lesson["title"],
            command=lambda content=lesson: speak_text(
                content["title"] + ". " + content["content"]
            ),
            bg="#DCEAF7",
            fg="#12304A",
            font=("Arial", 10, "bold"),
            padx=8,
            pady=5,
            wraplength=380
        ).grid(
            row=index // 2,
            column=index % 2,
            padx=5,
            pady=4,
            sticky="ew"
        )

    # Stop narration button
    tk.Button(
        voice_frame,
        text="Stop Voice",
        command=stop_voice,
        bg="#F5D6D6",
        fg="#8B0000",
        font=("Arial", 10, "bold"),
        padx=8,
        pady=5
    ).grid(
        row=1,
        column=1,
        padx=5,
        pady=4,
        sticky="ew"
    )

    # Make the two columns expand equally
    voice_frame.columnconfigure(0, weight=1)
    voice_frame.columnconfigure(1, weight=1)

    # Frame for lesson content
    text_frame = tk.Frame(lesson_window, bg="#FFFFFF")
    text_frame.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=15
    )

    # Scrollbar
    scrollbar = tk.Scrollbar(text_frame)
    scrollbar.pack(side="right", fill="y")

    # Lesson display area
    lesson_display = tk.Text(
        text_frame,
        wrap="word",
        font=("Arial", 13),
        bg="#FFFFFF",
        fg="#17202A",
        padx=20,
        pady=15,
        spacing1=5,
        spacing2=3,
        spacing3=10,
        yscrollcommand=scrollbar.set
    )
    lesson_display.pack(
        side="left",
        fill="both",
        expand=True
    )

    scrollbar.config(command=lesson_display.yview)

    # Configure heading styles
    lesson_display.tag_configure(
        "lesson_title",
        font=("Arial", 17, "bold"),
        foreground="#123F70"
    )

    lesson_display.tag_configure(
        "section_heading",
        font=("Arial", 13, "bold"),
        foreground="#B22222"
    )

    # Keep image references
    lesson_display.image_refs = []

    # Image filenames for each lesson
    image_files = {
        "Functions of the Kidneys": [
            "lesson1_kidney_functions.png",
            "lesson1_kidney_functions_2.png",
            "lesson1_kidney_functions_3.png"
        ],

        "Glomerular Filtration": [
            "lesson2_glomerular_filtration.png",
            "lesson2_glomerular_filtration_2.png",
            "lesson2_glomerular_filtration_3.png"
        ],

        "Tubular Reabsorption and Secretion": [
            "lesson3_tubular_reabsorption_secretion.png",
            "lesson3_tubular_reabsorption_secretion_2.png",
            "lesson3_tubular_reabsorption_secretion_3.png"
        ]
    }

    # Points where the second image will appear
    middle_positions = {
        "Functions of the Kidneys":
            "5. REGULATION OF BLOOD PRESSURE",

        "Glomerular Filtration":
            "4. GLOMERULAR FILTRATION RATE (GFR)",

        "Tubular Reabsorption and Secretion":
            "4. MECHANISMS OF TUBULAR TRANSPORT"
    }

    # Function to insert an image
    def insert_lesson_image(image_name):

        image_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "images",
            image_name
        )

        try:
            pil_image = Image.open(image_path).convert("RGBA")

            new_width = max(1, pil_image.width // 2)
            new_height = max(1, pil_image.height // 2)

            pil_image = pil_image.resize(
                (new_width, new_height),
                Image.Resampling.LANCZOS
            )

            lesson_image = ImageTk.PhotoImage(pil_image)

        except Exception as error:
            print(
                f"Could not load image {image_name}: {error}"
            )
            return

        lesson_display.image_refs.append(lesson_image)

        lesson_display.image_create(
            "end",
            image=lesson_image,
            align="center"
        )

        lesson_display.insert("end", "\n\n")

    # Display all lessons
    for lesson in lessons:

        title = lesson["title"]

        # Get the three images for this lesson
        images = image_files.get(title, [])

        # Display lesson title
        lesson_display.insert(
            "end",
            title + "\n\n",
            "lesson_title"
        )

        # Display first image below title
        if len(images) >= 1:
            insert_lesson_image(images[0])

        # Display lesson content
        for line in lesson["content"].splitlines():

            heading = line.strip()

            # Insert second image at the middle
            if heading == middle_positions.get(title):

                if len(images) >= 2:
                    insert_lesson_image(images[1])

            # Display coloured section headings
            if heading and (
                heading.isupper()
                or (
                    heading[0].isdigit()
                    and "." in heading[:3]
                )
            ):
                lesson_display.insert(
                    "end",
                    line + "\n",
                    "section_heading"
                )

            else:
                lesson_display.insert(
                    "end",
                    line + "\n"
                )

        # Insert third image after lesson content
        if len(images) >= 3:
            insert_lesson_image(images[2])

        # Add space before the next lesson
        lesson_display.insert("end", "\n\n")

    # Prevent editing of lesson content
    lesson_display.config(state="disabled")

def gui_search_topics():

    search_window = tk.Toplevel()
    search_window.title("Search Kidney Physiology Topics")
    search_window.geometry("850x650")
    search_window.configure(bg="#F4F7FA")

    # Main heading
    heading = tk.Label(
        search_window,
        text="SEARCH KIDNEY PHYSIOLOGY TOPICS",
        font=("Arial", 20, "bold"),
        bg="#F4F7FA",
        fg="#12304A"
    )
    heading.pack(pady=20)

    # Search area
    search_frame = tk.Frame(
        search_window,
        bg="#F4F7FA"
    )
    search_frame.pack(pady=10)

    search_entry = tk.Entry(
        search_frame,
        font=("Arial", 13),
        width=45
    )
    search_entry.pack(side="left", padx=5)

    # Results area
    result_frame = tk.Frame(
        search_window,
        bg="#FFFFFF"
    )
    result_frame.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=15
    )

    scrollbar = tk.Scrollbar(result_frame)
    scrollbar.pack(side="right", fill="y")

    result_display = tk.Text(
        result_frame,
        wrap="word",
        font=("Arial", 12),
        bg="#FFFFFF",
        fg="#263746",
        padx=20,
        pady=15,
        spacing1=4,
        spacing3=8,
        yscrollcommand=scrollbar.set
    )
    result_display.pack(
        side="left",
        fill="both",
        expand=True
    )

    scrollbar.config(command=result_display.yview)

    # Style lesson titles
    result_display.tag_configure(
        "result_title",
        font=("Arial", 15, "bold"),
        foreground="#123F70"
    )

    # Style highlighted search terms
    result_display.tag_configure(
        "highlight",
        background="#FFF176",
        foreground="#000000",
        font=("Arial", 12, "bold")
    )

    def perform_search():

        search_term = search_entry.get().strip().lower()

        result_display.config(state="normal")
        result_display.delete("1.0", "end")

        if not search_term:
            result_display.insert(
                "end",
                "Please enter a search term."
            )
            result_display.config(state="disabled")
            return

        found = False

        for lesson in get_lessons().values():

            title = lesson["title"]
            content = lesson["content"]

            if (
                search_term in title.lower()
                or search_term in content.lower()
            ):

                result_display.insert(
                    "end",
                    title + "\n\n",
                    "result_title"
                )

                result_display.insert(
                    "end",
                    content + "\n\n"
                )

                result_display.insert(
                    "end",
                    "=" * 65 + "\n\n"
                )

                found = True

        if not found:

            result_display.insert(
                "end",
                "No matching topic found. Please try another search."
            )

        else:

            # Highlight every occurrence of the search term
            position = "1.0"

            while True:

                match_position = result_display.search(
                    search_term,
                    position,
                    stopindex="end",
                    nocase=True
                )

                if not match_position:
                    break

                end_position = (
                    f"{match_position}+{len(search_term)}c"
                )

                result_display.tag_add(
                    "highlight",
                    match_position,
                    end_position
                )

                position = end_position

            # Return to the beginning of the results
            result_display.see("1.0")

        result_display.config(state="disabled")

    # Search button
    search_button = tk.Button(
        search_frame,
        text="Search",
        command=perform_search,
        font=("Arial", 12, "bold"),
        bg="#174A70",
        fg="white",
        activebackground="#0D3553",
        activeforeground="white",
        padx=15,
        cursor="hand2"
    )
    search_button.pack(side="left", padx=5)

    # Allow Enter key to perform a search
    search_entry.bind(
        "<Return>",
        lambda event: perform_search()
    )

    search_entry.focus_set()

    result_display.config(state="disabled")


def gui_take_quiz():

    if len(QUESTIONS) < 10:
        messagebox.showerror(
            "Quiz Error",
            "The quiz requires at least 10 questions."
        )
        return

    quiz_window = tk.Toplevel()
    quiz_window.title("Kidney Physiology Quiz")
    quiz_window.geometry("800x650")
    quiz_window.configure(bg="#F4F7FA")

    score = 0
    question_index = 0

    # Store the learner's answers for review
    review_data = []

    # Store the current feedback for voice narration
    feedback_message = [""]

    # Main heading
    heading = tk.Label(
        quiz_window,
        text="KIDNEY PHYSIOLOGY QUIZ",
        font=("Arial", 22, "bold"),
        bg="#F4F7FA",
        fg="#12304A"
    )
    heading.pack(pady=20)

    # Progress information
    progress_label = tk.Label(
        quiz_window,
        font=("Arial", 12, "bold"),
        bg="#F4F7FA",
        fg="#405365"
    )
    progress_label.pack(pady=8)

    # Progress bar
    progress_bar = tk.Canvas(
        quiz_window,
        width=650,
        height=14,
        bg="#DCE3E9",
        highlightthickness=0
    )
    progress_bar.pack(pady=5)

    progress_bar.create_rectangle(
        0, 0, 0, 14,
        fill="#238B57",
        width=0,
        tags="progress"
    )

    # Question display area
    question_frame = tk.Frame(
        quiz_window,
        bg="#FFFFFF",
        padx=20,
        pady=20
    )
    question_frame.pack(
        fill="x",
        padx=40,
        pady=20
    )

    question_label = tk.Label(
        question_frame,
        font=("Arial", 14, "bold"),
        bg="#FFFFFF",
        fg="#263746",
        wraplength=650,
        justify="left"
    )
    question_label.pack(anchor="w")

    # Answer options
    answer_frame = tk.Frame(
        quiz_window,
        bg="#F4F7FA"
    )
    answer_frame.pack(
        pady=10,
        padx=60,
        anchor="w"
    )

    selected_answer = tk.StringVar(value="")

    # Voice control buttons
    voice_frame = tk.Frame(
        quiz_window,
        bg="#F4F7FA"
    )
    voice_frame.pack(pady=8)

    def listen_to_question():

        question = QUESTIONS[question_index]

        spoken_text = question["question"] + ". "

        for option, answer in question["options"].items():

            spoken_text += f"Option {option}. {answer}. "

        speak_text(spoken_text)

    def listen_to_feedback():

        if feedback_message[0]:
            speak_text(feedback_message[0])

    listen_question_button = tk.Button(
        voice_frame,
        text="Listen to Question",
        command=listen_to_question,
        font=("Arial", 10, "bold"),
        bg="#DCEAF7",
        fg="#12304A",
        padx=10,
        pady=6
    )
    listen_question_button.pack(side="left", padx=5)

    feedback_button = tk.Button(
        voice_frame,
        text="Listen to Feedback",
        command=listen_to_feedback,
        font=("Arial", 10, "bold"),
        bg="#E2F0E7",
        fg="#238B57",
        padx=10,
        pady=6,
        state="disabled"
    )
    feedback_button.pack(side="left", padx=5)

    stop_button = tk.Button(
        voice_frame,
        text="Stop Voice",
        command=stop_voice,
        font=("Arial", 10, "bold"),
        bg="#F5D6D6",
        fg="#8B0000",
        padx=10,
        pady=6
    )
    stop_button.pack(side="left", padx=5)

    # Feedback display
    feedback_label = tk.Label(
        quiz_window,
        text="",
        font=("Arial", 11, "bold"),
        bg="#F4F7FA",
        fg="#405365",
        wraplength=700,
        justify="left"
    )
    feedback_label.pack(padx=40, pady=5)

    def show_question():

        question = QUESTIONS[question_index]

        percentage = int((question_index / 10) * 100)

        progress_label.config(
            text=(
                f"Question {question_index + 1} of 10"
                f"     |     {percentage}% completed"
            )
        )

        progress_bar.coords(
            "progress",
            0,
            0,
            650 * percentage / 100,
            14
        )

        question_label.config(
            text=question["question"]
        )

        selected_answer.set("")

        feedback_message[0] = ""
        feedback_label.config(text="")
        feedback_button.config(state="disabled")

        next_button.config(
            text="Next",
            command=next_question
        )

        for widget in answer_frame.winfo_children():
            widget.destroy()

        for option, answer in question["options"].items():

            tk.Radiobutton(
                answer_frame,
                text=f"{option}. {answer}",
                variable=selected_answer,
                value=option,
                font=("Arial", 12),
                bg="#F4F7FA",
                fg="#263746",
                activebackground="#F4F7FA",
                wraplength=650,
                justify="left",
                anchor="w",
                padx=10,
                pady=7
            ).pack(anchor="w")

    def show_quiz_review():

        review_window = tk.Toplevel()
        review_window.title("Quiz Answer Review")
        review_window.geometry("850x700")
        review_window.configure(bg="#F4F7FA")

        review_heading = tk.Label(
            review_window,
            text="QUIZ ANSWER REVIEW",
            font=("Arial", 20, "bold"),
            bg="#F4F7FA",
            fg="#12304A"
        )
        review_heading.pack(pady=20)

        # Voice controls for answer review
        review_voice_frame = tk.Frame(
            review_window,
            bg="#F4F7FA"
        )
        review_voice_frame.pack(pady=5)

        # Stop narration
        tk.Button(
            review_voice_frame,
            text="Stop Voice",
            command=stop_voice,
            font=("Arial", 10, "bold"),
            bg="#F5D6D6",
            fg="#8B0000",
            padx=10,
            pady=6
        ).pack()

        # Function to read an individual reviewed question
        def listen_to_review(item):

            spoken_text = (
                item["question"] + ". "
            )

            for option, answer in item["options"].items():

                spoken_text += (
                    f"Option {option}. {answer}. "
                )

            spoken_text += (
                f"Your answer was "
                f"{item['selected_answer']}. "
                f'{item["options"][item["selected_answer"]]}. '
            )

            spoken_text += (
                f"The correct answer is "
                f"{item['correct_answer']}. "
                f'{item["options"][item["correct_answer"]]}. '
            )

            if item["is_correct"]:

                spoken_text += "Your answer was correct. "

            else:

                spoken_text += "Your answer was incorrect. "

            spoken_text += (
                "Explanation: "
                + item["explanation"]
            )

            speak_text(spoken_text)

        # Create a listening button for each question
        review_button_frame = tk.Frame(
            review_window,
            bg="#F4F7FA"
        )
        review_button_frame.pack(pady=8)

        for index, item in enumerate(review_data):

            tk.Button(
                review_button_frame,
                text=f"Listen {index + 1}",
                command=lambda selected_item=item:
                    listen_to_review(selected_item),
                font=("Arial", 9, "bold"),
                bg="#DCEAF7",
                fg="#12304A",
                padx=8,
                pady=5
            ).grid(
                row=index // 5,
                column=index % 5,
                padx=4,
                pady=4
            )

        review_frame = tk.Frame(
            review_window,
            bg="#FFFFFF"
        )
        review_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        scrollbar = tk.Scrollbar(review_frame)
        scrollbar.pack(side="right", fill="y")

        review_display = tk.Text(
            review_frame,
            wrap="word",
            font=("Arial", 12),
            bg="#FFFFFF",
            fg="#263746",
            padx=20,
            pady=15,
            spacing1=5,
            spacing3=8,
            yscrollcommand=scrollbar.set
        )
        review_display.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.config(command=review_display.yview)

        review_display.tag_configure(
            "question_heading",
            font=("Arial", 13, "bold"),
            foreground="#123F70"
        )

        review_display.tag_configure(
            "correct",
            foreground="#238B57",
            font=("Arial", 12, "bold")
        )

        review_display.tag_configure(
            "incorrect",
            foreground="#B22222",
            font=("Arial", 12, "bold")
        )

        review_display.tag_configure(
            "explanation",
            foreground="#405365",
            font=("Arial", 11),
            lmargin1=15,
            lmargin2=15
        )

        for index, item in enumerate(review_data):

            review_display.insert(
                "end",
                f"QUESTION {index + 1}\n",
                "question_heading"
            )

            review_display.insert(
                "end",
                item["question"] + "\n\n"
            )

            review_display.insert(
                "end",
                "Your answer: "
            )

            review_display.insert(
                "end",
                f'{item["selected_answer"]}. '
                f'{item["options"][item["selected_answer"]]}\n',
                "correct" if item["is_correct"] else "incorrect"
            )

            review_display.insert(
                "end",
                "Correct answer: "
                f'{item["correct_answer"]}. '
                f'{item["options"][item["correct_answer"]]}\n'
            )

            if item["is_correct"]:

                review_display.insert(
                    "end",
                    "Result: Correct\n",
                    "correct"
                )

            else:

                review_display.insert(
                    "end",
                    "Result: Incorrect\n",
                    "incorrect"
                )

                review_display.insert(
                    "end",
                    "\nExplanation: "
                    + item["explanation"] + "\n",
                    "explanation"
                )

            review_display.insert(
                "end",
                "\n" + "=" * 65 + "\n\n"
            )

        review_display.config(state="disabled")

    def next_question():

        nonlocal score

        user_answer = selected_answer.get()

        if not user_answer:
            messagebox.showwarning(
                "No Answer Selected",
                "Please select an answer before continuing.",
                parent=quiz_window
            )
            return

        question = QUESTIONS[question_index]

        correct_answer = question["answer"]

        is_correct = user_answer == correct_answer

        explanation = question["explanation"]

        # Save the question and learner's answer for review
        review_data.append({
            "question": question["question"],
            "options": question["options"].copy(),
            "selected_answer": user_answer,
            "correct_answer": correct_answer,
            "is_correct": is_correct,
            "explanation": explanation
        })

        if is_correct:

            score += 1

            feedback_message[0] = (
                "Well done! Your answer is correct."
            )

            feedback_label.config(
                text=feedback_message[0],
                fg="#238B57"
            )

        else:

            correct_option = question["options"][correct_answer]

            feedback_message[0] = (
                "Your answer is incorrect. "
                f"The correct answer is "
                f"{correct_answer}. {correct_option}. "
                f"Explanation: {explanation}"
            )

            feedback_label.config(
                text=feedback_message[0],
                fg="#B22222"
            )

        feedback_button.config(state="normal")

        # Prevent changing the answer after submission
        for widget in answer_frame.winfo_children():
            widget.config(state="disabled")

        next_button.config(text="Continue")

        next_button.config(
            command=advance_question
        )

    def advance_question():

        nonlocal question_index

        question_index += 1

        if question_index < 10:
            show_question()

        else:
            finish_quiz()

    def finish_quiz():

        result = {
            "score": score,
            "total_questions": 10
        }

        result_file = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "latest_result.json"
        )

        try:

            with open(result_file, "w") as file:
                json.dump(result, file, indent=4)

        except OSError as error:

            messagebox.showerror(
                "Saving Error",
                f"Could not save your quiz result:\n{error}",
                parent=quiz_window
            )
            return

        progress_label.config(
            text="Quiz completed — 100%!"
        )

        progress_bar.coords(
            "progress",
            0,
            0,
            650,
            14
        )

        question_label.config(
            text=(
                "QUIZ COMPLETED!\n\n"
                f"Your final score is {score} out of 10."
            )
        )

        for widget in answer_frame.winfo_children():
            widget.destroy()

        voice_frame.destroy()
        feedback_label.destroy()
        next_button.destroy()

        # Buttons shown after completing the quiz
        result_button_frame = tk.Frame(
            quiz_window,
            bg="#F4F7FA"
        )
        result_button_frame.pack(pady=20)

        review_button = tk.Button(
            result_button_frame,
            text="Review Answers",
            command=show_quiz_review,
            font=("Arial", 12, "bold"),
            bg="#238B57",
            fg="white",
            width=16,
            pady=8,
            cursor="hand2"
        )
        review_button.pack(side="left", padx=10)

        close_button = tk.Button(
            result_button_frame,
            text="Close",
            command=quiz_window.destroy,
            font=("Arial", 12, "bold"),
            bg="#174A70",
            fg="white",
            width=16,
            pady=8,
            cursor="hand2"
        )
        close_button.pack(side="left", padx=10)

        messagebox.showinfo(
            "Quiz Completed",
            f"You scored {score} out of 10.\n\n"
            "Your result has been saved.\n"
            "You can now review your answers.",
            parent=quiz_window
        )

    # Next button
    next_button = tk.Button(
        quiz_window,
        text="Next",
        command=next_question,
        font=("Arial", 12, "bold"),
        bg="#174A70",
        fg="white",
        activebackground="#0D3553",
        activeforeground="white",
        width=15,
        pady=7,
        cursor="hand2"
    )
    next_button.pack(pady=15)

    show_question()

def gui_view_latest_result():

    result_window = tk.Toplevel()
    result_window.title("Latest Quiz Result")
    result_window.geometry("500x350")
    result_window.configure(bg="#F4F7FA")

    heading = tk.Label(
        result_window,
        text="LATEST QUIZ RESULT",
        font=("Arial", 20, "bold"),
        bg="#F4F7FA",
        fg="#12304A"
    )
    heading.pack(pady=30)

    result_file = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "latest_result.json"
    )

    try:

        with open(result_file, "r") as file:
            result = json.load(file)

        score = result["score"]
        total_questions = result["total_questions"]

        result_text = (
            f"Your latest score is:\n\n"
            f"{score} out of {total_questions}"
        )

    except FileNotFoundError:

        result_text = "No quiz result has been saved yet."

    except (json.JSONDecodeError, KeyError, TypeError):

        result_text = "The saved quiz result is invalid or corrupted."

    result_label = tk.Label(
        result_window,
        text=result_text,
        font=("Arial", 17, "bold"),
        bg="#F4F7FA",
        fg="#263746",
        justify="center"
    )
    result_label.pack(pady=30)

    close_button = tk.Button(
        result_window,
        text="Close",
        command=result_window.destroy,
        font=("Arial", 12, "bold"),
        bg="#174A70",
        fg="white",
        width=15,
        cursor="hand2"
    )
    close_button.pack(pady=15)

def run_gui():

    window = tk.Tk()

    window.title("Kidney Physiology Learning System")
    window.geometry("900x700")
    window.configure(bg="#F4F7FA")

    # Main heading
    heading = tk.Label(
        window,
        text="KIDNEY PHYSIOLOGY LEARNING SYSTEM",
        font=("Arial", 24, "bold"),
        bg="#F4F7FA",
        fg="#12304A"
    )
    heading.pack(pady=(45, 20))

    # Welcome message
    welcome = tk.Label(
        window,
        text="Welcome! Select an activity to begin.",
        font=("Arial", 17, "bold"),
        bg="#F4F7FA",
        fg="#263746"
    )
    welcome.pack(pady=15)

    # Short description
    description = tk.Label(
        window,
        text="Explore kidney physiology, search topics and test your knowledge.",
        font=("Arial", 13),
        bg="#F4F7FA",
        fg="#405365"
    )
    description.pack(pady=5)

    # Button container
    button_frame = tk.Frame(
        window,
        bg="#F4F7FA"
    )
    button_frame.pack(pady=30)

    # Button styling
    button_style = {
        "font": ("Arial", 15, "bold"),
        "width": 32,
        "bg": "#174A70",
        "fg": "#FFFFFF",
        "activebackground": "#0D3553",
        "activeforeground": "#FFFFFF",
        "relief": "raised",
        "bd": 2,
        "pady": 12,
        "cursor": "hand2"
    }

    # Read Lessons
    tk.Button(
        button_frame,
        text="1. Read Lessons",
        command=gui_read_lessons,
        **button_style
    ).pack(pady=9)

    # Search Topics
    tk.Button(
        button_frame,
        text="2. Search Topics",
        command=gui_search_topics,
        **button_style
    ).pack(pady=9)

    # Take Quiz
    tk.Button(
        button_frame,
        text="3. Take Quiz",
        command=gui_take_quiz,
        **button_style
    ).pack(pady=9)

    # View Latest Quiz Result
    tk.Button(
        button_frame,
        text="4. View Latest Quiz Result",
        command=gui_view_latest_result,
        **button_style
    ).pack(pady=9)

    # Exit
    tk.Button(
        button_frame,
        text="5. Exit",
        command=window.destroy,
        **button_style
    ).pack(pady=9)

    # Footer
    footer = tk.Label(
        window,
        text="Kidney Physiology Learning System",
        font=("Arial", 10),
        bg="#F4F7FA",
        fg="#526575"
    )
    footer.pack(side="bottom", pady=15)

    window.mainloop()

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
    run_gui()
