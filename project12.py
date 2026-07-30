import random

people = list(range(1, 61))
random.shuffle(people)

print("Press Enter to select a person.")

for i in range(5):
    input()
    print(f"Person {i+1}: {people[i]}")