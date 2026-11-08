# Jeffrey Bolk
# 2026-11-08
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
