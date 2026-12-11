#: University admission

Matric_Marks = int(input("Enter your Matric Marks: "))
Inter_marks = int(input("Enter Your Inter Marks: "))
Test_marks = int(input("Enter your Test marks: "))

matric_persentage = Matric_Marks/1200 * 100
print(matric_persentage)
inter_persentage = Inter_marks/1200 * 100
print(inter_persentage)

if matric_persentage >= 60 and inter_persentage >= 50 and Test_marks >= 70:
    print("Your Eligible for Admission")
else:
    print("Your Not Eligible for Admission")