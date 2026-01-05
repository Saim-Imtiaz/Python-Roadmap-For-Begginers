# To store fruit names in list

list = []

f1 = input("Enter Fruit Name:")
list.append(f1)

f2 = input("Enter Fruit Name:")
list.append(f2)

f3 = input("Enter Fruit Name:")
list.append(f3)

f4 = input("Enter Fruit Name:")
list.append(f4)

f5 = input("Enter Fruit Name:")
list.append(f5)

f6 = input("Enter Fruit Name:")
list.append(f6)

f7 = input("Enter Fruit Name:")
list.append(f7)

print(list)

# To print st of students in sorted manner

marks = []

st_m = int(input("Enter Marks Here: "))
marks.append(st_m)

st_m = int(input("Enter Marks Here: "))
marks.append(st_m)

st_m = int(input("Enter Marks Here: "))
marks.append(st_m)

st_m = int(input("Enter Marks Here: "))
marks.append(st_m)

st_m = int(input("Enter Marks Here: "))
marks.append(st_m)

st_m = int(input("Enter Marks Here: "))
marks.append(st_m)

marks.sort()

print(marks)


# To sum a list with 4 numbers

list = [25, 63, 58, 92]

print(sum(list))


# To count number of zeros in a tuple

list = [8, 0, 0, 5, 0, 7, 0]

print(list.count(0))