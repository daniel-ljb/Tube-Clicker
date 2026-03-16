letters = []
numbers = []

with open("temp.txt") as f:
    for line in f:
        line = line.rstrip()
        if line:
            if line[0].isdigit():
                numbers.append(line)
            else:
                letters.append(line)

num_i = 0
result = []

print(len(numbers))
print(len([x for x in letters if "Special" not in x]))

for l in letters:
    if "Special" not in l:
        result.append(f"{l};{numbers[num_i]}")
        num_i += 1
    else:
        result.append(l)

with open("output.txt", "a") as out_file:
    out_file.write("\n".join(result) + "\n")