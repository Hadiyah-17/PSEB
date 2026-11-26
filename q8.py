
nums = [3, 5, 3, 8, 5, 3, 9]

frequency = {}

for i in nums:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1

unique = list(frequency.keys())

most_frequent = max(frequency, key=frequency.get)

print("Unique numbers:", unique)
print("Most frequent:", most_frequent)
print("Appears:", frequency[most_frequent], "times")


# dict = {0: 0}
# for i in nums:
#     if i == {0}:
    
    
