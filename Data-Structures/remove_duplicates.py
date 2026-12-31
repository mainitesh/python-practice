nums = [1,2,3,4,5,5,6,7,8,9,9]
unique_nums = []
for n in nums:
    if n not in unique_nums:
        unique_nums.append(n)
print(unique_nums)
print(set(unique_nums))