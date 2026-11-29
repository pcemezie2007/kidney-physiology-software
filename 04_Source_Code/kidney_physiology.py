# Generative AI acknowledgement:
# ChatGPT assisted with planning of this application, and occasionally with verification of codes.


import json
import os
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pyttsx3
import threading

QUESTIONS = [
    {
        "question": "1. What is the primary function of the kidneys?",
        "options": {
            "A": "Digestion of food",
            "B": "Removal of waste products from blood",
            "C": "Production of insulin",
            "D": "Absorption of oxygen"
        },
        "answer": "B",
        "explanation": "The kidneys filter the blood and remove waste products, excess water and other substances that the body does not need."
    },
    {
        "question": "2. Where does glomerular filtration occur?",
        "options": {
            "A": "Collecting duct",
            "B": "Loop of Henle",
            "C": "Renal corpuscle",
            "D": "Ureter"
        },
        "answer": "C",
        "explanation": "Glomerular filtration takes place in the renal corpuscle, which consists of the glomerulus and Bowman's capsule."
    },
    {
        "question": "3. Which blood vessel carries blood into the glomerulus?",
        "options": {
            "A": "Efferent arteriole",
            "B": "Afferent arteriole",
            "C": "Renal vein",
            "D": "Ureter"
        },
        "answer": "B",
        "explanation": "The afferent arteriole carries blood into the glomerulus, while the efferent arteriole carries blood away."
    },
    {
        "question": "4. Which substance is normally retained in the blood during glomerular filtration?",
        "options": {
            "A": "Water",
            "B": "Glucose",
            "C": "Small ions",
            "D": "Blood cells"
        },
        "answer": "D",
        "explanation": "Blood cells are normally too large to pass through the glomerular filtration barrier, so they remain in the bloodstream."
    },
    {
        "question": "5. What is tubular reabsorption?",
        "options": {
            "A": "Movement of substances from blood into urine",
            "B": "Movement of substances from tubular fluid back into blood",
            "C": "Production of blood cells",
            "D": "Filtration of blood in the liver"
        },
        "answer": "B",
        "explanation": "Tubular reabsorption is the movement of useful substances from the tubular fluid back into the blood."
    },
    {
        "question": "6. Which substance is normally reabsorbed by the kidneys?",
        "options": {
            "A": "Glucose",
            "B": "Red blood cells",
            "C": "Large plasma proteins",
            "D": "Bacteria"
        },
        "answer": "A",
        "explanation": "Glucose is normally filtered at the glomerulus and almost completely reabsorbed in the proximal tubule under normal conditions."
    },
    {
        "question": "7. Which hormone is produced by the kidneys to stimulate red blood cell production?",
        "options": {
            "A": "Insulin",
            "B": "Thyroxine",
            "C": "Erythropoietin",
            "D": "Adrenaline"
        },
        "answer": "C",
        "explanation": "The kidneys produce erythropoietin, a hormone that stimulates the bone marrow to produce red blood cells."
    },
    {
        "question": "8. Which electrolyte is important in regulating fluid balance?",
        "options": {
            "A": "Sodium",
            "B": "Iron",
            "C": "Iodine",
            "D": "Fluoride"
        },
        "answer": "A",
        "explanation": "Sodium is the major extracellular cation and plays an important role in regulating extracellular fluid volume and fluid balance."
    },
    {
        "question": "9. What is tubular secretion?",
        "options": {
            "A": "Movement of substances from tubular fluid into blood",
            "B": "Movement of substances from blood into tubular fluid",
            "C": "Movement of blood into the kidney",
            "D": "Formation of red blood cells"
        },
        "answer": "B",
        "explanation": "Tubular secretion is the movement of substances from the blood into the tubular fluid for elimination in urine."
    },
    {
        "question": "10. Which vitamin is activated by the kidneys?",
        "options": {
            "A": "Vitamin C",
            "B": "Vitamin B12",
            "C": "Vitamin E",
            "D": "Vitamin D"
        },
        "answer": "D",
        "explanation": "The kidneys convert 25-hydroxyvitamin D into its active form, calcitriol, which helps regulate calcium and phosphate balance."
    }
]

def get_lessons():

    lessons = {
       
        "1": {
            "title": "Functions of the Kidneys",
            "content": """
INTRODUCTION

The kidneys are two bean-shaped organs located
retroperitoneally on the posterior abdominal wall,
usually extending from approximately T12 to L3.

Each kidney contains about one million nephrons,
which are the functional units responsible for
urine formation and the regulation of the internal
environment of the body.

MAJOR FUNCTIONS OF THE KIDNEYS

1. EXCRETION OF METABOLIC WASTE PRODUCTS

The kidneys remove waste products and unwanted
substances from the blood through urine.

Examples include:
- Urea, produced from protein metabolism.
- Creatinine, produced from muscle creatine metabolism.
- Uric acid, produced from purine metabolism.
- Metabolites of certain drugs and toxins.

Clinical relevance:
Reduced kidney function can lead to the accumulation
of waste products, including urea and creatinine,
in the blood.

2. REGULATION OF WATER BALANCE

The kidneys regulate the amount of water retained
or excreted by the body.

When the body has excess water, the kidneys can
produce a larger volume of dilute urine.

When water is limited, the kidneys conserve water
by producing a smaller volume of concentrated urine.

Antidiuretic hormone (ADH), also called vasopressin,
plays an important role in regulating water
reabsorption in the collecting ducts.

Clinical relevance:
Impaired water regulation may contribute to
dehydration, fluid overload and abnormalities
in plasma sodium concentration.

3. REGULATION OF ELECTROLYTE BALANCE

The kidneys maintain appropriate concentrations
of important electrolytes in the body.

These include:
- Sodium (Na+).
- Potassium (K+).
- Calcium (Ca2+).
- Phosphate.
- Chloride (Cl-).
- Magnesium (Mg2+).

The kidneys regulate the reabsorption and secretion
of these electrolytes according to the body's needs.

Clinical relevance:
Impaired renal regulation can cause abnormalities
such as hyperkalaemia, hypokalaemia and disturbances
of calcium and phosphate balance.

4. MAINTENANCE OF ACID-BASE BALANCE

The kidneys help maintain normal blood pH by:

- Reabsorbing filtered bicarbonate.
- Secreting hydrogen ions.
- Generating new bicarbonate.
- Excreting acid as ammonium and titratable acids.

These processes work together with the lungs
to maintain acid-base homeostasis.

Clinical relevance:
Reduced kidney function may result in metabolic
acidosis because of impaired acid excretion and
reduced bicarbonate regeneration.

5. REGULATION OF BLOOD PRESSURE

The kidneys regulate blood pressure through
several mechanisms, including:

- Regulation of sodium and water balance.
- Control of extracellular fluid volume.
- Release of renin from juxtaglomerular cells.

Renin initiates the renin-angiotensin-aldosterone
system (RAAS).

This system influences blood vessel constriction,
sodium retention and water retention, thereby
contributing to blood pressure regulation.

Clinical relevance:
Abnormal renal sodium handling and inappropriate
activation of the RAAS can contribute to hypertension.

6. PRODUCTION OF ERYTHROPOIETIN

Erythropoietin (EPO) is a hormone produced mainly
by specialised interstitial fibroblast-like cells
in the kidneys.

It stimulates the bone marrow to produce red blood
cells, particularly in response to reduced oxygen
availability.

Clinical relevance:
Chronic kidney disease may reduce erythropoietin
production, contributing to anaemia.

7. ACTIVATION OF VITAMIN D

The kidneys convert 25-hydroxyvitamin D into its
biologically active form, 1,25-dihydroxyvitamin D,
also called calcitriol.

This conversion is carried out by the enzyme
1-alpha-hydroxylase, mainly in the proximal tubule.

Calcitriol helps regulate intestinal calcium and
phosphate absorption and supports normal bone
mineralisation.

Clinical relevance:
Reduced kidney function can impair calcitriol
production, contributing to disturbances of
calcium, phosphate and bone metabolism.

8. GLUCONEOGENESIS

The kidneys contribute to glucose production
through gluconeogenesis, particularly during
prolonged fasting.

This process involves the formation of glucose
from non-carbohydrate substances such as lactate
and certain amino acids.

The liver is also a major organ responsible
for gluconeogenesis.

9. METABOLISM AND CLEARANCE OF SUBSTANCES

The kidneys participate in the metabolism,
degradation and clearance of several hormones
and biologically active substances.

They also contribute to the elimination of
many medications and their metabolites.

SUMMARY

The kidneys are essential for maintaining
homeostasis.

Their major functions include waste excretion,
regulation of water and electrolytes, acid-base
balance, blood pressure regulation, erythropoietin
production, vitamin D activation and metabolic
functions.

When kidney function is impaired, several body
systems may be affected.
"""
},
        
        "2": {
            "title": "Glomerular Filtration",
            "content": """
INTRODUCTION

Glomerular filtration is the first stage of urine formation.
It is the process by which water and small dissolved
substances move from the blood in the glomerular
capillaries into Bowman's space.

1. THE RENAL CORPUSCLE

Glomerular filtration occurs in the renal corpuscle,
which consists of:

- The glomerulus: a network of specialised capillaries.
- Bowman's capsule: a cup-shaped structure surrounding
  the glomerulus.

Blood enters the glomerulus through the afferent arteriole
and leaves through the efferent arteriole.

2. THE GLOMERULAR FILTRATION BARRIER

The filtration barrier has three main components:

1. Fenestrated glomerular capillary endothelium.
2. Glomerular basement membrane.
3. Podocyte slit diaphragms.

Together, these structures allow water and small
molecules to pass while normally restricting blood
cells and most plasma proteins.

3. WHAT IS FILTERED?

Substances that normally pass into Bowman's space include:

- Water.
- Glucose.
- Amino acids.
- Sodium and other electrolytes.
- Urea.
- Creatinine.

Blood cells and most large plasma proteins are normally
retained within the circulation.

4. GLOMERULAR FILTRATION RATE (GFR)

GFR is the volume of fluid filtered by all the glomeruli
per unit time.

In a typical healthy young adult, GFR is approximately
125 mL/min, although it varies with age, body size and
other physiological factors.

GFR is an important measure of kidney function.

5. FACTORS AFFECTING GFR

GFR is influenced by:

- Glomerular capillary hydrostatic pressure.
- Bowman's space hydrostatic pressure.
- Plasma colloid osmotic pressure.
- The filtration coefficient.

Changes in these factors can increase or decrease GFR.

6. REGULATION OF GFR

The kidneys regulate GFR through mechanisms including:

- Myogenic response: changes in afferent arteriolar
  resistance in response to blood pressure changes.
- Tubuloglomerular feedback: communication between the
  macula densa and the afferent arteriole.
- Hormonal and nervous system influences.

7. CLINICAL IMPORTANCE

A reduced GFR may indicate impaired kidney function.

Conditions such as dehydration, shock, urinary
obstruction and kidney disease can affect GFR.

GFR is commonly estimated using blood creatinine
and other patient characteristics.

SUMMARY

Glomerular filtration is the first stage of urine
formation. It takes place in the renal corpuscle.
The filtration barrier selectively allows water and
small substances into Bowman's space while normally
retaining blood cells and most plasma proteins.
GFR describes the rate at which this filtration occurs.
"""
},
        
        "3": {
            "title": "Tubular Reabsorption and Secretion",
            "content": """
INTRODUCTION

After glomerular filtration, the filtered fluid enters
the renal tubules. The tubules modify this fluid through
reabsorption and secretion to produce the final urine.

1. TUBULAR REABSORPTION

Tubular reabsorption is the movement of substances from
the tubular fluid back into the blood.

It allows the kidneys to return useful substances to
the circulation and prevent their excessive loss in urine.

Examples of reabsorbed substances include:

- Glucose.
- Amino acids.
- Sodium.
- Bicarbonate.
- Water.
- Phosphate.

2. TUBULAR SECRETION

Tubular secretion is the movement of substances from
the blood into the tubular fluid.

It helps the kidneys remove unwanted substances and
regulate electrolyte and acid-base balance.

Examples include:

- Hydrogen ions.
- Potassium ions.
- Ammonium.
- Certain drugs and organic acids.

3. MAJOR SITES OF REABSORPTION

PROXIMAL CONVOLUTED TUBULE

The proximal tubule reabsorbs approximately:

- 65–70% of filtered sodium and water.
- Most filtered bicarbonate.
- Nearly all filtered glucose and amino acids
  under normal conditions.
- A large proportion of filtered phosphate.

LOOP OF HENLE

The loop of Henle contributes to the concentration
and dilution of tubular fluid.

- Descending limb: highly permeable to water.
- Thick ascending limb: reabsorbs sodium, potassium
  and chloride, but is relatively impermeable to water.

DISTAL CONVOLUTED TUBULE

The distal tubule contributes to the regulation
of sodium, chloride and calcium reabsorption.

COLLECTING DUCT

The collecting duct fine-tunes the final urine.

- Antidiuretic hormone (ADH) increases water
  reabsorption.
- Aldosterone increases sodium reabsorption and
  promotes potassium secretion in the appropriate
  collecting duct cells.

4. MECHANISMS OF TUBULAR TRANSPORT

Substances move across tubular cells through
different transport mechanisms, including:

- Active transport: requires energy directly or
  indirectly.
- Passive transport: occurs down an electrochemical
  gradient without direct energy expenditure.
- Facilitated diffusion: uses membrane transport
  proteins without direct energy expenditure.
- Osmosis: movement of water across a selectively
  permeable membrane.

The sodium-potassium ATPase pump is particularly
important in driving many tubular transport processes.

5. CLINICAL IMPORTANCE

Abnormal tubular reabsorption or secretion can cause
important clinical problems.

Examples include:

- Glycosuria due to impaired glucose reabsorption.
- Electrolyte disturbances.
- Bicarbonate loss and metabolic acidosis.
- Impaired urine concentration.
- Potassium abnormalities.

6. RELATIONSHIP WITH URINE FORMATION

The amount of a substance excreted in urine depends
on filtration, reabsorption and secretion.

In simplified terms:

Excretion = Filtration - Reabsorption + Secretion

SUMMARY

Tubular reabsorption returns useful substances from
the tubular fluid to the blood, while tubular secretion
moves substances from the blood into the tubular fluid.

These processes occur at different sites along the
nephron and are essential for regulating body water,
electrolytes, acid-base balance and the final composition
of urine.
"""
},

    }

    return lessons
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


