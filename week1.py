"""Week 1: baseline assessment, basics practice and five exercises.
Run:  python week1.py   (results are saved to baseline_results.txt)"""
import platform, subprocess, datetime

log = []
def say(text):
    print(text)
    log.append(text)

say(f"Date: {datetime.datetime.now():%d-%m-%Y %H:%M}")
say(f"Python: {platform.python_version()}")
for tool in (["git", "--version"], ["jupyter", "--version"]):
    try:
        say(subprocess.check_output(tool, text=True).strip())
    except Exception:
        say(f"{tool[0]}: NOT FOUND")

# Day 1: baseline assessment
QUESTIONS = [
    ("Python", "What does len([1, 2, 3]) return?", "3"),
    ("Python", "What is 7 // 2?", "3"),
    ("Logic", "True and not True gives? (True/False)", "false"),
    ("Logic", "Next number: 2, 6, 12, 20, ?", "30"),
    ("Data", "Median of 3, 9, 1, 7, 5?", "5"),
    ("Data", "Mean of 4, 8, 12?", "8"),
]
say("\n--- Baseline assessment ---")
score = 0
for area, question, answer in QUESTIONS:
    reply = input(f"[{area}] {question} ").strip()
    ok = reply.lower() == answer
    score += ok
    say(f"[{area}] {question} -> {reply} ({'correct' if ok else 'wrong'})")
say(f"Score: {score}/{len(QUESTIONS)}")

# Day 3: variables, data types, input/output
say("\n--- Variables and input/output ---")
name = input("Your name: ")
age = int(input("Your age: "))
height = float(input("Your height in metres: "))
for value in (name, age, height):
    print(f"You entered {value!r}")
    say(f"Data type: {type(value).__name__}")

# Day 4: five conditional and loop exercises
say("\n--- Exercises ---")
say("1. Even/odd: " + ", ".join(f"{n}={'even' if n % 2 == 0 else 'odd'}" for n in range(1, 6)))
say(f"2. Largest of 12, 45, 7: {max(12, 45, 7)}")
total = 0
for n in range(1, 101):
    total += n
say(f"3. Sum of 1 to 100: {total}")
say("4. Table of 7: " + ", ".join(str(7 * i) for i in range(1, 11)))
primes = [n for n in range(2, 51) if all(n % d for d in range(2, int(n**0.5) + 1))]
say(f"5. Primes up to 50: {primes}")

with open("baseline_results.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(log) + "\n")
print("\nSaved baseline_results.txt")
