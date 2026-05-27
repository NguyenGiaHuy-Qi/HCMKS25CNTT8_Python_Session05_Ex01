data = []
for i in range (1,4):
    print("Chi nhánh",i)
    for j in range (1,4):
        doanhthu = (input(f"Tháng {j}: "))
        data.append((i,j,doanhthu))
for chinhanh, thang, doanhthu in data:
    print(f"Chi nhánh {chinhanh} tháng {thang} doanh thu: {doanhthu}")

