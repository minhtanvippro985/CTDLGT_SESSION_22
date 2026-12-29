list_employees = [
    {"id" : "nv01" ,"full_name" : "Nguyen Van Cuong" , "department" : "Giám đốc"},
    {"id" : "nv02" ,"full_name" : "Tran Thanh Binh" , "department" : "Kế toán"},
    {"id" : "nv03" ,"full_name" : "Luu Duc Cuong" , "department" : "Ké toán"},
    {"id" : "nv04" ,"full_name" : "Ngo Gia Cuong" , "department" : "Nhân sự"},
    {"id" : "nv05" ,"full_name" : "Pham Nguyen Binh" , "department" : "Nhan su"},
    {"id" : "nv06" ,"full_name" : "Nguyen Minh" , "department" : "Giám đốc"},
]

list_employees.sort(key = lambda nv:nv["full_name"].split()[-1].strip())

def binary_search_by_name(array, name , low , hight):
    if low <= hight:
        mid = (low + hight) // 2
        if name.strip().lower() == array[mid]["full_name"].split()[-1].strip().lower():
            left = right = mid
            while left > 0 and array[left - 1]["full_name"].split()[-1].strip().lower() == name.strip().lower():
                left -= 1
            while right < len(array) - 2 and array[left - 1]["full_name"].split()[-1].strip().lower() == name.strip().lower():
                right += 1
            return array[left:right+1]
        elif name.strip().lower() > array[mid]["full_name"].split()[-1].strip().lower():
            return binary_search_by_name(array , name , mid + 1 , hight)
        else:
            return binary_search_by_name(array , name , low, mid - 1)
    return []

name = input("Nhap ten can tim")
result = binary_search_by_name(list_employees, name , 0 , len(list_employees) - 1)
if result:
    print("Tim thay")
    for found in result:
        print(f"{found['full_name']} - {found['department']}")