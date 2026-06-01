def BubbleSort(array):
    n = len(array) - 1

    while n >= 1:
        i = 0
        while i < n:
            if array[i] > array[i + 1]:
                temp = array[i]
                array[i] = array[i + 1]
                array[i + 1] = temp
            i = i + 1
        n = n - 1
array1 = [9, 8, 2, 5]
BubbleSort(array1)
print("Sorted Array:", array1)