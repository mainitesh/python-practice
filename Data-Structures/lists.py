marks = [70, 80,100]
marks.append(90)
marks.remove(80)
marks.sort()
print(marks)
print("The highest marks are:", max(marks))
print("The average marks are:", sum(marks) / len(marks))