def summation(num):
    numList = []
    counter = 0
    for i in range (0,num):
        counter += 1
        numList.append(counter)
    return sum(numList)