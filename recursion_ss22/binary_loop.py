def binary_search(array , value):
    left , right , step = 0 , len(array) -1 , 0 

    while left <= right:
        mid = (left + right) // 2 
        step += 1

        if array[mid] == value:
            return mid , step
        elif array[mid] > value:
            right = mid - 1
        else:
            left = mid + 1
    return None , step

def binary_search_print(array , value):
    left , right , step = 0 , len(array) -1 , 0 

    while left <= right:
        mid = (left + right) // 2 
        step += 1

        if array[mid] == value:
            index_left , index_right = mid, mid
            while index_left >= 0 and array[index_left] == value :
                index_left -= 1

            while index_right <= len(array) - 1 and array[index_right] == value:
                index_right += 1
            return mid , step
        elif array[mid] > value:
            right = mid - 1
        else:
            left = mid + 1
    return None , step




value = 5 

a = [2 , 6 , 3 , 5 , 67 , 3 , 5 , 5 ,6]
index , step = binary_search(a , value)
index_left , index_right , step = binary_search_print(a , value)

if index is not None:
    print(f"Timf thay phan tu {value} trong mang vi tri")
    for i in range(index_left , index_right + 1):
        print(f"{i}" , end="")
    print(f"\n so lan tim kiem {step}")
else:
    print(f"khong tim thay phan tu nao co gia tri {value}")


