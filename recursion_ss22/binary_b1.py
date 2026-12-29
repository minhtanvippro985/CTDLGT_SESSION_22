list_employees = [
    {"id" : "nv01" ,"full_name" : "Nguyen Van Cuong" , "department" : "Giám đốc"},
    {"id" : "nv02" ,"full_name" : "Tran Thanh Binh" , "department" : "Kế toán"},
    {"id" : "nv03" ,"full_name" : "Luu Duc Cuong" , "department" : "Kế toán"},
    {"id" : "nv04" ,"full_name" : "Ngo Gia Cuong" , "department" : "Nhân sự"},
    {"id" : "nv05" ,"full_name" : "Pham Nguyen Binh" , "department" : "Nhan su"},
    {"id" : "nv06" ,"full_name" : "Nguyen Minh" , "department" : "Giám đốc"},
]

list_employees.sort(key = lambda nv:nv["department"].split()[-1].strip())

def binary_search_by_department(array, dept_target, low, high):
    target = dept_target.strip().lower()
    
    if low <= high:
        mid = (low + high) // 2
        mid_dept = array[mid]["department"].strip().lower()
        
        if target == mid_dept:
            left = right = mid
            
            # Mở rộng sang trái để lấy hết nhân viên cùng phòng ban
            while left > 0 and array[left - 1]["department"].strip().lower() == target:
                left -= 1
                
            # Mở rộng sang phải để lấy hết nhân viên cùng phòng ban
            while right < len(array) - 1 and array[right + 1]["department"].strip().lower() == target:
                right += 1
                
            return array[left:right + 1]
            
        elif target > mid_dept:
            return binary_search_by_department(array, dept_target, mid + 1, high)
        else:
            return binary_search_by_department(array, dept_target, low, mid - 1)
            
    return []

dept_input = input("Nhap department can tim: ")
result = binary_search_by_department(list_employees, dept_input, 0, len(list_employees) - 1)

if result:
    print("Tim thay:")
    for found in result:
        print(f"{found['full_name']} - {found['department']}")
else:
    print("Khong tim thay nhan vien nao thuoc phong ban nay.")