# Beginner Workout Planning Expert System
### Author: **Maaz Mustafa**  
### Domain: **Health & Fitness**

This repository contains a **rule-based Expert System** created to recommend beginner-friendly workout plans based on user profiles. The system uses explicit **IF–THEN rules**, making every decision fully explainable and transparent — the core strength of expert systems.

The rules were **inspired by patterns observed in public fitness datasets** on Kaggle (such as activity level, BMI, and workout type relationships). However, the final system remains *purely rule-based* and does **not** use machine learning models.

---

## 📌 Features

- 🧠 **Rule-based inference engine** (no ML)  
- 💬 **Interactive CLI** for user input  
- 🏋️ **Personalized workout recommendations**  
- 🔍 **Clear explanations** for why a plan was chosen  
- 📂 **Demo mode** to test predefined example profiles  
- ⚙️ **Easy to modify or expand** rule base  

---

## 🎯 Purpose of the System

This project helps beginners choose a safe and appropriate workout plan by evaluating:

- Age  
- Current fitness level  
- Weekly time available  
- Primary fitness goal  
- Joint issues  
- Heart/respiratory issues  

Based on these factors, the system selects the most suitable workout category and provides a structured weekly plan.

---

## 🧠 Why a Rule-Based Expert System?

Expert systems are ideal for domains where:

- Decisions must be **transparent**  
- Knowledge can be expressed as **IF–THEN** rules  
- Users need **trustworthy, explainable** recommendations  

Unlike machine learning models, rule-based systems allow you to see **exactly which rule fired** and why.

---

## 📊 Data-Inspired Rule Design (Option B)

While the final system uses manual rules, I explored open fitness datasets on Kaggle to understand:

- Common beginner workout structures  
- Links between time availability and fitness goals  
- How beginners with joint issues are typically trained  
- Patterns in fat-loss vs muscle-gain recommendations  

These observations helped shape the logic of the rule base.

---

## 🏗️ System Architecture

### **1. Knowledge Base**
A collection of IF–THEN rules, organized with priorities such as:

- Low-impact plan for users with joint issues  
- Fat-loss plan if goal = fat loss and time ≥ 3 hours  
- Time-efficient plan for busy beginners  
- Muscle-gain plan for motivated beginners/intermediate users  
- A catch-all simple starter plan  

### **2. Inference Engine**
Uses **forward chaining**:

1. Check all rules against user input  
2. Collect all matching rules  
3. Sort them by priority  
4. Return the most specific rule  

### **3. User Interface**
A simple and clean command-line interaction where users answer questions about:

- Age  
- Fitness level  
- Goals  
- Time available  
- Health concerns  

---

## ▶️ How to Run the System

### **Interactive Mode (Recommended)**

```bash
python beginner_workout_expert_system.py
```
### **Demo Mode (Predefined Profiles)**

```bash
python beginner_workout_expert_system.py --demo
```
