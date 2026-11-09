# Jeffrey Bolk
# 2026-11-08
# Problem sets (1-5)

import random


##### Problem Set 1 #####
# Rotate an array to the right by a given value

# Array rotation function
def cyclic_rotation(a = [], k=0):

    # Repeat for number of rotations
    for x in range(k):
        
        # Save last value in arr
        make_first_num = a[len(a) - 1]

        # Rotate arr to the right
        for i in range(len(a)-1, 0, -1):
            a[i] = a[i - 1]

        # Assign first value of arr to last value
        a[0] = make_first_num

    # Return rotated array
    return a

# Test Variables
rotation = 5
myArr = []
for i in range(1, 101):
    myArr.append(random.randrange(100))

# Original array myArr
print(f'\n\nOriginal Array:\n{myArr}')
for i in range(0, len(myArr)):
    print(f'Entry {i+1}: {myArr[i]}')

# Call function
myArr = cyclic_rotation(myArr, rotation)

# Print numbers shifted by rotation
print(f'\n\nArray rotated by {rotation}\n{myArr}')
for i in range(0, len(myArr)):
    print(f'Entry {i+1}: {myArr[i]}')


##### Problem Set 2 #####
# Find missing value in incremental array

def perm_missing_elem(arr=[]):
    length = len(arr)
    # Calculate the sum of an incremental array of len(arr)
    sumNum = (length/2) * (2+(length-1)) # AI Assisted Formula: https://chatgpt.com/share/6af0c7fd-8440-83e9-b04b-8c41207d858f
    
    # Calculate the actual sum of arr
    x = sum(arr)

    # Compare the two sums to calculate the value that is missing
    return (int(length-(x-sumNum)+1)) # Use int() to clean output

# Test the function
a = [98, 36, 52, 67, 22, 89, 2, 8, 29, 7,
    51, 26, 75, 19, 79, 46, 6, 45, 63, 74,
    9, 57, 18, 55, 24, 5, 90, 11, 78, 17,
    83, 54, 43, 20, 56, 53, 93, 40, 60, 84,
    16, 13, 73, 25, 66, 23, 33, 91, 34, 32,
    47, 87, 35, 94, 44, 72, 39, 86, 14, 62,
    99, 97, 12, 80, 100, 92, 69, 68, 101, 65,
    41, 88, 28, 38, 37, 15, 31, 61, 71, 21,
    58, 4, 49, 59, 10, 81, 95, 70, 85, 1,
    50, 30, 3, 76, 64, 48, 42, 27, 82, 96]

print(perm_missing_elem(a))


##### Problem Set 3 #####
# Find the number that appears less than twice in an array

# After asking about an efficient math formula to calculate the odd value,
# the LLM prompted me towards the XOR operation. This operation compares the bit 
# value of each number. When you apply the XOR to two identical numbers, they equal zero.
# Since the XOR operation is cumulative, the final result will equal the odd numbered value.

# An alternative could be to loop through the array and count the 
# number of times each number appears in the array. Then you could return that value. 
# Example of this alternative method is given at the bottom of the script
 
def odd_occurrences_in_array(arr=[]):
    missingNum = 0
    for x in arr:
        missingNum ^= x # AI LLM prompt guided me to the XOR operator
    return(missingNum)

a = [42, 17, 89, 42, 63, 17, 105,
    89, 63, 256, 105, 512, 256, 512,
    777, 888, 777, 999, 888]

# Looking for 999 or a[17]
print(odd_occurrences_in_array(a))

# Inefficient example
#####################
def odd_occurrences_in_array_inefficient(arr=[]):
    missingNum = 0
    numRep = [[0,0]]

    # For each element in arr
    for x in arr:

        # Compare the element of arr to every element in numRep
        for y in range(len(numRep)):

            # If there is a match, add one to the number of repetitions
            # Otherwise add it to the numRep nested array
            if x == numRep[y][0]:
                numRep[y][1] += 1
                break
            if y == len(numRep)-1:
                numRep.append([x,1])

    # Find the value that has no repetition, or [i,1], 
    # Where i is the value and 1 is the number of appearances in the array
    for y in numRep:
        if y[1] == 1:
            missingNum = y[0]
            break

    return(missingNum)

# print(odd_occurrences_in_array_inefficient(a))


##### Problem Set 4 #####
# Find the number that appears less than twice in an array

# I started with the function passing_cars_inefficient()
# This function works well. However, it run with a time complexity of O(N^2).
# This is because there are nested loops. I prompted an LLM to view my solution and
# provide a analysis on the efficiency. It was then able to provide a few steps to
# decrease the time complexity to O(N). 

# Efficiency assisted with: https://chatgpt.com/share/6af0ed47-28e0-83ea-bf0d-b6a91ac1ef1f
def passing_cars(arr=[]):
    numPass = 0
    eastCar = 0
    # loop through array
    for x in range(len(arr)):

        # Break if pairs exceed 10e9
        if(numPass > 10e9):
            numPass = -1
            break

        # Count east-bound cars
        if a[x] == 0:
            eastCar += 1

        # Add all eastbound car-count if a west-bound car approaches
        if a[x] == 1:
            numPass += eastCar
    return(numPass)

# Inefficient Example
#####################
def passing_cars_inefficient(arr=[]):
    numPass = 0
    # Loop through array
    for x in range(len(arr)):

        # Break if pairs exceed 10e9
        if(numPass > 10e9):
            numPass = -1
            break

        # If a east-bound car is detected
        if arr[x] == 0:

            # Loop through the array to calculate the number of west-bound
            # vehicles passed the one east-bound vehicle
            for y in range(x, len(arr)):
                if arr[y] == 1:
                    numPass += 1

    return(numPass)

# Testing the function
a = [0, 1, 1, 0, 0, 1, 0, 1, 1, 0,
    1, 0, 0, 1, 0, 1, 1, 0, 1, 0,
    0, 1, 1, 0, 1, 0]

# Expected result: 84
print(passing_cars(a))
#print(passing_cars_inefficient(a))


##### Problem Set 5 #####
# Returns the smallest positive integer that does not occur in an array

# Selection sorting function from lecture
def sort(a):
    length = len(a)
    i = 0
    while i < length-1:
        s = i # Minimum value variable
        p = i + 1 # pointer variable
        while p < length:
            if a[p] < a[s]:
                s = p
            p += 1
        if s != i:
            a[i], a[s] = a[s], a[i]
        i+=1

# Missing integer function
def missing_integer(arr=[]):
    # Sort array
    sort(arr)

    # Return 1 if only below 0 or if index 0 is greater than one
    if arr[len(arr)-1] <= 0 or arr[0] > 1:
        return(1)
    j = arr[0] # pointer variable behind a[x]
    
    # Loop through sorted array and find discontinuous number
    for x in range(len(arr)):

        # If pointer is greater than 0, is not a duplicate, 
        # and is not equal to the consecutive number
        if j > 0 and j != arr[x] and j != arr[x]-1: 
            return (j+1)

        # Move pointer
        j = arr[x]

    # If pointer is equal to the last value
    if j == arr[len(arr)-1]:
        return (j+1)

# Testing the function
a = [14, -82, 3, 91, 27, 1, 456, 8, -19, 62, 5, 103, 2, 77, -341, 11, 38, 6, 
     219, 4, 17, 55, -7, 9, 81, 12, 333, 7, 29, 64, -100, 15, 42, 18, 501, 10,
     93, 21, 13, 88, 2, 14, 91, 3, 27, 456, 8, 62, 5, 103, -999, 701, 36, 19, 
     222, 47, 600, 31, 75, 16, 84, 250, -55, 39, 67, 120, 444, 23, 98, 52, 11,
     77, 29, 64, 1, 38, 6, 219, 4, 17, 555, 808, 900, 1000, -450, 72, 34, 26, 
     49, 58, 33, 22, 41, 63, 87, 95, 110, 135, 160, 190, -23, -76, -501, -888,
     0, 0, 0, 14, 27, 91, 3, 8, 5, 12, 18, 21, 42, 55, 77, 103, 200, 300, 400,
     500, 700, 800, 900, 999, 1001, 1500, 24, 35, 46, 57, 68, 79, 90, 101, 112,
     123, -1000, -2000, -50000, 99999, 100000, 1000000, -1000000, 250000, 
     750000, 999999]

#b = [0]
#c = [1,2,3,4]
#d = [-1,-2,-4]
#e = [1]
#f = [2] 

print(missing_integer(a))


# FILE END