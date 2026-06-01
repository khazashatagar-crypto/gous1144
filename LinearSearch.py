def LinearSearch(array,element):
    i=0
    while  i<len(array):
        if array[i]==element:
            return i
        i=i+1
    return -1
arr=[5,6,7,8]
key=7
pos=LinearSearch(arr,key)
if pos==-1:
    print("Element is not present in array")
else:
    print("Element is present at",arr[pos])
