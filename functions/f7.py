marks = int(input("Enter your marks: "))
def avg(marks):
    total = 0
    count = 0
    for num in marks:
        total += num
        count +=1

    avg = total/count
    return avg

# print(avg)

