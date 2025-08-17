import random

def ranList() -> list: 
    randomList = []
    n = random.randint(0, 20)
    for i in range(n):
        randomList.append(random.randint(1, 20))
        randomList.sort()
    return randomList

def ranTarget() -> int: 
    n = random.randint(0, 20)
    return n


def binarySearch(list0: list, target: int): 
    low = 0
    high = len(list0) - 1
    
    while low <= high: 
        mid = (low + high)
        guess = list0[mid]
        if guess == target: 
            return mid
        if guess > target: 
            high = mid - 1 
        else: 
            low = mid + 1 
    return None


def main(): 
    x = ranList()
    y = ranTarget()
    print(x, y)
#    myList = [1, 3, 5, 7, 9, 10]
    print(binarySearch(x, y))


if __name__ == '__main__':
    main() 



