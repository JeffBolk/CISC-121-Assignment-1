# Jeffrey Bolk
# 2026-11-08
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