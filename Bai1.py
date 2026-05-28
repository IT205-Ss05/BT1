# Vòng lặp ngoài duyệt theo tháng
# Vòng lặp trong duyệt theo chi nhánh
number_month = 3
number_company = int(input("Nhập số chi nhánh : "))
result = ""

for month in range(1, number_month + 1):
    for company in range(1, number_company + 1):
        cost = int(input(f"Nhap doanh thu tháng {month} , chi nhánh {company} :"))
        result += f"Doanh thu tháng {month} , chi nhánh {company} : {cost} \n" 
        
print(result)        