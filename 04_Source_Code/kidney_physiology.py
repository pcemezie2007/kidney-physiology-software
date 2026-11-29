# Generative AI acknowledgement:
# ChatGPT assisted with planning of this application, and occasionally with verification of codes.


import json
import os
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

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
        
