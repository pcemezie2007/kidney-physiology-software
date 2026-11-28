# Generative AI acknowledgement:
# ChatGPT assisted with planning of this application, and occasionally with verification of codes.


import json
import os
import tkinter as tk
from tkinter import messagebox

QUESTIONS = [
    {
        "question": "1. What is the primary function of the kidneys?",
        "options": {
            "A": "Digestion of food",
            "B": "Removal of waste products from blood",
            "C": "Production of insulin",
            "D": "Absorption of oxygen"
        },
        "answer": "B"
    },
    {
        "question": "2. Where does glomerular filtration occur?",
        "options": {
            "A": "Collecting duct",
            "B": "Loop of Henle",
            "C": "Renal corpuscle",
            "D": "Ureter"
        },
        "answer": "C"
    },
    {
        "question": "3. Which blood vessel carries blood into the glomerulus?",
        "options": {
            "A": "Efferent arteriole",
            "B": "Afferent arteriole",
            "C": "Renal vein",
            "D": "Ureter"
        },
        "answer": "B"
    },
    {
        "question": "4. Which substance is normally retained in the blood during glomerular filtration?",
        "options": {
            "A": "Water",
            "B": "Glucose",
            "C": "Small ions",
            "D": "Blood cells"
        },
        "answer": "D"
    },
    {
        "question": "5. What is tubular reabsorption?",
        "options": {
            "A": "Movement of substances from blood into urine",
            "B": "Movement of substances from tubular fluid back into blood",
            "C": "Production of blood cells",
            "D": "Filtration of blood in the liver"
        },
        "answer": "B"
    },
    {
        "question": "6. Which substance is normally reabsorbed by the kidneys?",
        "options": {
            "A": "Glucose",
            "B": "Red blood cells",
            "C": "Large plasma proteins",
            "D": "Bacteria"
        },
        "answer": "A"
    },
    {
        "question": "7. Which hormone is produced by the kidneys to stimulate red blood cell production?",
        "options": {
            "A": "Insulin",
            "B": "Thyroxine",
            "C": "Erythropoietin",
            "D": "Adrenaline"
        },
        "answer": "C"
    },
    {
        "question": "8. Which electrolyte is important in regulating fluid balance?",
        "options": {
            "A": "Sodium",
            "B": "Iron",
            "C": "Iodine",
            "D": "Fluoride"
        },
        "answer": "A"
    },
    {
        "question": "9. What is tubular secretion?",
        "options": {
            "A": "Movement of substances from tubular fluid into blood",
            "B": "Movement of substances from blood into tubular fluid",
            "C": "Movement of blood into the kidney",
            "D": "Formation of red blood cells"
        },
        "answer": "B"
    },
    {
        "question": "10. Which vitamin is activated by the kidneys?",
        "options": {
            "A": "Vitamin C",
            "B": "Vitamin B12",
            "C": "Vitamin E",
            "D": "Vitamin D"
        },
        "answer": "D"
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

