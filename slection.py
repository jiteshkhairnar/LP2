def selection(arr):
    size=len(arr)
    for i in range (size):
        min= i
        for j in range(i+1,size):
                if arr[i] > arr[j]:
                    min = j

                    arr[i], arr[min]=arr[min], arr[i]

        
arr =[]

a = int(input("enter size of an array: "))

for i in range (a):
    print("write a number: ")
    b=int(input())
    arr.append(b)





selection(arr)

print(arr)