def binary_search_rec(array , value , low , hight):
    if low <= hight:
        mid = (low + hight) // 2
        if array[mid] == value:
            return mid
        elif array[mid] > value:
            return binary_search_rec(array , value , low , mid - 1)
        else:
            return binary_search_rec(array , value , mid + 1 , hight)

    return None


array = ["tan" , "tan2" , "tan3" , "minh" , "long" , "nguyen" , "quang" , "tien"]
value = "minh"

index = binary_search_rec(array , value , 0 , len(array) - 1)

if index is not None:
    print(f"Tim thay {value} o {index}")
else :
    print(f"Khong tim thay {value}")