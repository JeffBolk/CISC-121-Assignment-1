# Jeffrey Bolk
# 2026-11-08
# Find missing value in incremental array

def perm_missing_elem(arr=[]):
    length = len(arr)
    # Calculate the sum of an incremental array of len(arr)
    sumNum = (length/2) * (2+(length-1)) # AI Assisted Formula: https://chatgpt.com/share/6af0c7fd-8440-83e9-b04b-8c41207d858f
    
    # Calculate the actual sum of arr
    x = sum(arr)

    # Compare the two sums to calculate the value that is missing
    return (int((length-(x-sumNum))+1)) # Use int() to clean output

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
