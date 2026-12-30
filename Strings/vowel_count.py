word = input("Enter a word: ").lower()
count = 0
for i in word:
    if i in 'aeiou':
        count += 1
        
print(f"The number of vowels in '{word}' is: {count}")
