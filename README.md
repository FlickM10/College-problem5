# 🩸 Diabetes Risk Assessment Script

A simple Python script designed to assess an individual's diabetes risk or status (Normal, High Risk, or Diabetic) based on two critical blood tests: Fasting Blood Glucose Level (FBGL) and Hemoglobin A1c (HA1c).

# ✨ Features

 - Dual Metric Evaluation: Assesses risk based on both FBGL (in mg/dL) and HA1c (%) levels, using established medical guidelines.

 - Risk Categorization: Clearly categorizes the patient's condition into three states: Normal, High Risk (often referred to as Prediabetes), or Diabetic.

 - Conflict Resolution Logic: Employs a specific internal logic to determine the final diagnosis when the FBGL and HA1c readings fall into different risk categories.

# ⚙️ Prerequisites

This script is written in Python 3. No external libraries are required.

To run this script, you only need to have a working Python environment installed on your system.

# 🚀 Installation and Setup

Since this is a single-file script, installation is minimal:

Save the Code: Save the provided code into a file named diabetes_check.py.

Open Terminal/Command Prompt: Navigate to the directory where you saved the file.


# 🏃 Usage

Run the script directly from your terminal and follow the prompts for input:
Bash

    python diabetes_check.py

# Example Session

The script will prompt you for the two required values:

    Enter the fasting blood glucose level(mg/dL): 110
    Enter the Hemoglobin A1c Level : 6.1
    The patient's condition is High Risk

# 🔬 Risk Assessment Criteria

The script uses the following diagnostic thresholds, which are based on standard recommendations (e.g., from the American Diabetes Association - ADA).

<img width="779" height="175" alt="image" src="https://github.com/user-attachments/assets/dec7753d-ad6e-42ff-b1f3-2259dacb3a94" />

Note: The script classifies a reading of exactly 100 mg/dL for FBGL or exactly 5.7% for HA1c as High Risk due to the use of strictly greater than (>) and strictly less than (<) operators in the conditional logic. For professional medical diagnosis, these boundary conditions should be reviewed.

# 🧠 Diagnostic Logic

The script assigns a numerical value to each condition: Normal (0), High Risk (1), and Diabetic (2).

It calculates the risk level for FBGL (condition1) and HA1c (condition2) separately, and then calculates the difference: Diff=condition2−condition1.

The final reported condition is determined by a logic that prioritizes the higher risk level if the two tests conflict.

  - If Diff=0: The results agree, and that condition is reported.

  - If Diff!=0: The test result indicating the higher risk (i.e., the larger numerical value) is typically the one reported as the final patient condition. For instance, if FBGL is Normal (0) but HA1c is High Risk (1), the result is High Risk.


## ⚠️ Disclaimer

This script is for informational and educational purposes only and is NOT a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of a qualified healthcare provider with any questions you may have regarding a medical condition.
