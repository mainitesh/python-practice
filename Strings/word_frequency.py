words = input("Enter a sentence: ").lower().split()
for word in words:
    frequency = words.count(word)
    print(f"The word '{word}' appears {frequency} times.")