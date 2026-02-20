print("Enter your text:")
lines = []
while True:
    s = input()
    if s == "":
        break
    lines.append(s)
normalized_lines = [line.lstrip() for line in lines]
normalized_text = "\n".join(normalized_lines)
print("\nNormalized text:\n")
print(normalized_text)
