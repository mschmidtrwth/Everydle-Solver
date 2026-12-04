# Everydle solver: Find smallest set of words that covers all answers
from pyscipopt import Model, quicksum

# Friendly flag: Only allow words that are in the answer set
friendly = False

# Set of letters and their positions in answer set
answer_set = set()

with open("answers.txt") as f:
    answers = [line.strip() for line in f]
    for answer in answers:
        for position, letter in enumerate(answer):
            answer_set.add((position, letter))

letter_lookup = {}
word_lookup = {}

filename = "words.txt" if not friendly else "answers.txt"
with open(filename) as f:
    words = [line.strip() for line in f]
    for word in words:
        for position, letter in enumerate(word):
            if (position, letter) not in letter_lookup:
                letter_lookup[(position, letter)] = set()
            letter_lookup[(position, letter)].add(word)
        word_lookup[word] = set((position, letter) for position, letter in enumerate(word))

model = Model("Everydle Solver")
x = {}
for word in words:
    x[word] = model.addVar(vtype="B", name=word)

for letter_pos in answer_set:
    model.addCons(quicksum(x[word] for word in letter_lookup[letter_pos]) >= 1)

model.setObjective(quicksum(x[word] for word in words), "minimize")
model.optimize()

sol = [word for word in words if model.getVal(x[word]) > 0.5]
print(f"Found solution with {len(sol)} words: {sol}")