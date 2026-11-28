
def min_max(numbers):
    
    smallest = numbers[0]
    largest = numbers[0]
    for num in numbers:
        if num < smallest:
            smallest = num

        if num > largest:
            largest = num
            
    return smallest, largest

    

print(min_max([2,5,6,7,11]))
        