#!/usr/bin/env python3
"""
Rule-Based Expert System for Beginner Workout Planning
Domain: Health & Fitness
Author: Maaz Mustafa
Date: December 2025

Description:
    This is a rule-based expert system that recommends a beginner-friendly
    workout plan based on a user's profile:
    - age
    - current fitness level
    - main fitness goal
    - weekly time available for training
    - joint issues
    - heart/respiratory issues

    The rules were designed manually as explicit IF–THEN logic, but they are
    inspired by common patterns found in public fitness datasets and typical
    beginner workout recommendations (e.g., people with low activity and higher
    body weight often start with more cardio-focused or low-impact plans).

Usage:
    Interactive mode:
        python3 beginner_workout_expert_system.py

    Demo mode (runs on predefined example profiles):
        python3 beginner_workout_expert_system.py --demo
"""

# ============================================================================
# KNOWLEDGE BASE: Rules for Beginner Workout Recommendations
# ============================================================================

WORKOUT_RULES = [
    {
        "name": "Low-Impact Starter (Health-Sensitive)",
        "priority": 1,
        "conditions": lambda u: (
            (u["age"] >= 45 or u["fitness_level"] in ["Sedentary", "Beginner"]) and
            (u["has_joint_issues"] or u["has_heart_or_respiratory_issues"])
        ),
        "plan": "Low-Impact Starter",
        "recommendation": [
            "- 3× per week: 20–30 minutes of brisk walking or easy cycling",
            "- 2× per week: light mobility & stretching (10–15 minutes)",
            "- Focus on comfort, breathing, and consistency over intensity",
            "- Consider talking to a doctor or trainer before increasing intensity"
        ],
        "explanation": (
            "You reported health or joint concerns with lower experience or higher age. "
            "A low-impact plan protects your joints and cardiovascular system while you "
            "build a basic fitness foundation."
        ),
    },
    {
        "name": "Fat Loss Focus (Beginner, Enough Time)",
        "priority": 2,
        "conditions": lambda u: (
            u["goal"] == "Fat Loss" and
            u["fitness_level"] in ["Beginner", "Intermediate"] and
            not u["has_joint_issues"] and
            u["weekly_time_hours"] >= 3
        ),
        "plan": "Beginner Fat Loss Plan",
        "recommendation": [
            "- 3–4× per week: 25–35 minutes of moderate cardio "
            "(walking incline, cycling, light jogging)",
            "- 2× per week: full-body bodyweight strength "
            "(squats to a chair, push-ups, rows, core)",
            "- Aim for 7,000–8,000+ steps per day",
            "- At least 1 full rest/recovery day per week"
        ],
        "explanation": (
            "Your main goal is fat loss, you have some workout time each week, and "
            "you do not report joint issues. Combining moderate cardio with simple "
            "full-body strength training is an effective and realistic starting point."
        ),
    },
    {
        "name": "Fat Loss Focus (Time-Crunched)",
        "priority": 2,
        "conditions": lambda u: (
            u["goal"] == "Fat Loss" and
            u["weekly_time_hours"] < 3
        ),
        "plan": "Time-Efficient Fat Loss Plan",
        "recommendation": [
            "- 3× per week: 20-minute brisk walk or light jog",
            "- On those days: add 5–10 minutes of bodyweight circuits "
            "(squats, wall push-ups, planks)",
            "- Increase daily movement with stairs, short walking breaks, and less sitting",
            "- Focus on consistency: small, regular sessions are better than rare long ones"
        ],
        "explanation": (
            "You want fat loss but have limited weekly time. Short, regular sessions and "
            "increased daily movement are the most realistic and sustainable approach for you."
        ),
    },
    {
        "name": "Muscle Gain Starter",
        "priority": 2,
        "conditions": lambda u: (
            u["goal"] == "Muscle Gain" and
            u["fitness_level"] in ["Beginner", "Intermediate"] and
            u["weekly_time_hours"] >= 3 and
            not u["has_joint_issues"]
        ),
        "plan": "Beginner Muscle Gain Plan",
        "recommendation": [
            "- 3× per week: full-body strength training (45–60 minutes per session)",
            "- Focus on: squats/leg presses, hip hinges, push, pull, and core exercises",
            "- 1–2 light cardio sessions (15–20 minutes) for general health",
            "- Prioritise sleep and balanced nutrition to support recovery"
        ],
        "explanation": (
            "You selected muscle gain, have enough weekly time, and no major joint issues. "
            "A 3× per week full-body strength routine is ideal for beginners and helps you "
            "learn the key movement patterns efficiently."
        ),
    },
    {
        "name": "General Fitness (Low Time & Low Experience)",
        "priority": 3,
        "conditions": lambda u: (
            u["goal"] == "General Fitness" and
            u["weekly_time_hours"] <= 2 and
            u["fitness_level"] in ["Sedentary", "Beginner"]
        ),
        "plan": "Gentle General Fitness Plan",
        "recommendation": [
            "- 3× per week: 15–20 minutes of walking or easy cycling",
            "- 2× per week: 10 minutes of light mobility work "
            "(neck, shoulders, hips, ankles)",
            "- Add 5-minute 'movement snacks' during the day (short walks, light stretching)",
            "- Gradually add a few minutes each week if it feels comfortable"
        ],
        "explanation": (
            "You are starting from a lower fitness base with limited time. Short, gentle "
            "sessions reduce the barrier to entry and help you build a consistent habit first."
        ),
    },
    {
        "name": "Balanced Fitness (Intermediate/Active)",
        "priority": 3,
        "conditions": lambda u: (
            u["goal"] == "General Fitness" and
            u["weekly_time_hours"] > 2 and
            u["fitness_level"] in ["Intermediate", "Active"]
        ),
        "plan": "Balanced Strength & Cardio Plan",
        "recommendation": [
            "- 2–3× per week: 30–45 minutes of strength training "
            "(full-body or upper/lower split)",
            "- 2× per week: 20–30 minutes of moderate cardio",
            "- 1 day: optional fun activity (sports, hiking, dancing, etc.)",
            "- At least 1 full recovery day each week"
        ],
        "explanation": (
            "You already have some fitness base and time to train. A balanced mix of "
            "strength, cardio, and fun activities supports long-term health and energy."
        ),
    },
    {
        "name": "Joint-Friendly Plan (Mobility Focus)",
        "priority": 3,
        "conditions": lambda u: (
            u["has_joint_issues"] and
            u["goal"] in ["General Fitness", "Fat Loss"] and
            not u["has_heart_or_respiratory_issues"]
        ),
        "plan": "Joint-Friendly Movement Plan",
        "recommendation": [
            "- 3× per week: 20–30 minutes of low-impact cardio "
            "(walking on flat ground, cycling, swimming if possible)",
            "- 2× per week: gentle strength training with bands or bodyweight "
            "in a pain-free range of motion",
            "- Daily: 5–10 minutes of light mobility and stretching",
            "- Pay close attention to pain levels and adjust intensity accordingly"
        ],
        "explanation": (
            "You reported joint issues, so a joint-friendly plan focusing on low-impact "
            "cardio, gentle strength, and mobility is the safest place to start."
        ),
    },
    {
        "name": "Simple Starter Plan (Catch-All)",
        "priority": 4,
        "conditions": lambda u: True,
        "plan": "Simple Starter Plan",
        "recommendation": [
            "- Aim for movement on 3–4 days per week",
            "- Start with 15–25 minutes of walking plus 5–10 minutes of basic strength "
            "(squats to a chair, wall push-ups, light core exercises)",
            "- Gradually increase time or intensity each week if you feel good",
            "- Keep at least 1 full rest day per week"
        ],
        "explanation": (
            "Your answers did not strongly match any specific rule, so this is a safe, "
            "simple starter plan to help you build the habit of regular movement."
        ),
    }
]

# ============================================================================
# INFERENCE ENGINE
# ============================================================================

def evaluate_user_profile(user_profile):
    """
    Evaluate a user profile against the workout rules.

    Args:
        user_profile (dict): profile with keys:
            age, fitness_level, goal, weekly_time_hours,
            has_joint_issues, has_heart_or_respiratory_issues

    Returns:
        dict: Best-matched rule (name, priority, plan, recommendation, explanation)
    """
    matched_rules = []

    for rule in WORKOUT_RULES:
        try:
            if rule["conditions"](user_profile):
                matched_rules.append(rule)
        except Exception as e:
            print(f"[ERROR] Evaluating rule '{rule['name']}': {e}")

    if matched_rules:
        # lower priority number = more specific / stronger rule
        matched_rules.sort(key=lambda r: r["priority"])
        return matched_rules[0]

    # Fallback (should not be needed because of catch-all rule)
    return WORKOUT_RULES[-1]


# ============================================================================
# CLI INPUT / OUTPUT
# ============================================================================

def get_user_input():
    """
    Collect user information interactively from the command line.

    Returns:
        dict: user_profile
    """
    print("\n" + "=" * 75)
    print("   BEGINNER WORKOUT PLANNING EXPERT SYSTEM")
    print("=" * 75 + "\n")

    # Age
    while True:
        try:
            age = int(input("🎂 Your age: ").strip())
            if age <= 0:
                print("   ⚠️  Please enter a positive number.")
                continue
            break
        except ValueError:
            print("   ⚠️  Please enter a valid number for age.")

    # Fitness level
    print("\n🏃 Current fitness level (choose one):")
    fitness_options = {
        "1": "Sedentary",
        "2": "Beginner",
        "3": "Intermediate",
        "4": "Active"
    }
    for k, v in fitness_options.items():
        print(f"   {k}. {v}")
    while True:
        choice = input("   Enter choice (1-4): ").strip()
        if choice in fitness_options:
            fitness_level = fitness_options[choice]
            break
        print("   ⚠️  Please enter a valid choice (1-4).")

    # Primary goal
    print("\n🎯 Primary goal (choose one):")
    goal_options = {
        "1": "Fat Loss",
        "2": "Muscle Gain",
        "3": "General Fitness"
    }
    for k, v in goal_options.items():
        print(f"   {k}. {v}")
    while True:
        choice = input("   Enter choice (1-3): ").strip()
        if choice in goal_options:
            goal = goal_options[choice]
            break
        print("   ⚠️  Please enter a valid choice (1-3).")

    # Weekly time available
    while True:
        try:
            weekly_time_hours = float(
                input("\n⏱️  Hours per week you can realistically train: ").strip()
            )
            if weekly_time_hours < 0:
                print("   ⚠️  Please enter a non-negative number.")
                continue
            break
        except ValueError:
            print("   ⚠️  Please enter a valid number (e.g., 1.5, 3, 4).")

    # Yes/No helpers
    def yes_no_to_bool(prompt):
        while True:
            ans = input(prompt).strip().lower()
            if ans in ["yes", "y"]:
                return True
            if ans in ["no", "n"]:
                return False
            print("   ⚠️  Please answer with yes or no.")

    print("\n⚕️  Health considerations (this does NOT replace medical advice):")
    has_joint_issues = yes_no_to_bool(
        "   Do you have existing joint issues (knees, hips, shoulders, etc.)? (yes/no): "
    )
    has_heart_or_respiratory_issues = yes_no_to_bool(
        "   Do you have heart or respiratory issues that affect exercise? (yes/no): "
    )

    user_profile = {
        "age": age,
        "fitness_level": fitness_level,
        "goal": goal,
        "weekly_time_hours": weekly_time_hours,
        "has_joint_issues": has_joint_issues,
        "has_heart_or_respiratory_issues": has_heart_or_respiratory_issues,
    }

    return user_profile


def display_recommendation(user_profile, rule):
    """
    Display the selected plan and explanation in a user-friendly way.
    """
    print("\n" + "=" * 75)
    print("   PERSONALIZED BEGINNER WORKOUT RECOMMENDATION")
    print("=" * 75 + "\n")

    print("📋 Your profile:")
    print(f"   - Age: {user_profile['age']}")
    print(f"   - Fitness level: {user_profile['fitness_level']}")
    print(f"   - Goal: {user_profile['goal']}")
    print(f"   - Weekly time available: {user_profile['weekly_time_hours']} hours")
    print(f"   - Joint issues: {'Yes' if user_profile['has_joint_issues'] else 'No'}")
    print(
        f"   - Heart/respiratory issues: "
        f"{'Yes' if user_profile['has_heart_or_respiratory_issues'] else 'No'}"
    )

    print("\n" + "─" * 75)
    print(f"✅ Recommended Plan: {rule['plan']}  (Rule: {rule['name']})")
    print("─" * 75 + "\n")

    print("🧠 Why this plan?")
    print("   " + rule["explanation"] + "\n")

    print("📆 Suggested weekly structure:")
    for line in rule["recommendation"]:
        print("   " + line)

    print(
        "\nℹ️  Disclaimer: This tool does not provide medical advice. "
        "If you have concerns or pre-existing conditions, please consult a "
        "health professional before starting a new exercise program.\n"
    )

    print("=" * 75 + "\n")


# ============================================================================
# MAIN LOOPS
# ============================================================================

def run_system():
    """
    Interactive CLI loop for creating workout plans for multiple users.
    """
    print("\n🤖 Welcome to the Beginner Workout Planning Expert System!")
    print("   This system suggests a beginner-friendly workout plan based on your profile.\n")

    session_count = 0

    while True:
        try:
            user_profile = get_user_input()
            rule = evaluate_user_profile(user_profile)
            display_recommendation(user_profile, rule)
            session_count += 1

            again = input("🔄 Create another plan for a different profile? (yes/no): ").strip().lower()
            if again not in ["yes", "y"]:
                print(f"\n✨ Generated {session_count} plan(s). Thanks for using the Expert System! 👋\n")
                break

        except KeyboardInterrupt:
            print("\n\n⛔ Interrupted by user. Exiting safely. Goodbye! 👋\n")
            break
        except Exception as e:
            print(f"\n❌ Unexpected error: {e}")
            print("   Please try again.\n")


def run_demo():
    """
    Run the expert system on predefined example profiles (for testing).
    """
    demo_users = [
        {
            "age": 52,
            "fitness_level": "Sedentary",
            "goal": "General Fitness",
            "weekly_time_hours": 1.5,
            "has_joint_issues": True,
            "has_heart_or_respiratory_issues": False,
        },
        {
            "age": 28,
            "fitness_level": "Beginner",
            "goal": "Fat Loss",
            "weekly_time_hours": 4.0,
            "has_joint_issues": False,
            "has_heart_or_respiratory_issues": False,
        },
        {
            "age": 24,
            "fitness_level": "Intermediate",
            "goal": "Muscle Gain",
            "weekly_time_hours": 5.0,
            "has_joint_issues": False,
            "has_heart_or_respiratory_issues": False,
        },
        {
            "age": 35,
            "fitness_level": "Beginner",
            "goal": "Fat Loss",
            "weekly_time_hours": 1.5,
            "has_joint_issues": False,
            "has_heart_or_respiratory_issues": False,
        },
    ]

    print("\n" + "=" * 75)
    print("   DEMO MODE: Running Example User Profiles")
    print("=" * 75 + "\n")

    for idx, profile in enumerate(demo_users, start=1):
        print(f"\n--- Demo User {idx} ---")
        rule = evaluate_user_profile(profile)
        display_recommendation(profile, rule)


# ============================================================================
# ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        run_demo()
    else:
        run_system()
