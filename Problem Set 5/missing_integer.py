# Jeffrey Bolk
# 2026-11-08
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