import re

pattern = r"\b\d{4}[A-Z]{2,4}\d{3}\b"
text = input("Enter text: ")
found = re.findall(pattern, text)

if found:
    for reg in found:
        print(reg)
else:
    print("No registration numbers found.")
