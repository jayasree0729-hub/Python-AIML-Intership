print("===== GREETING BOT =====")

name = input("Enter your name: ")

print(f"Hello, {name}!")

feeling = input("How are you today? ")

if feeling == "good":
    print(f"That's great, {name}!")
elif feeling == "bad":
    print(f"Hope you have a better day, {name}!")
else:
    print(f"Nice to meet you, {name}!")