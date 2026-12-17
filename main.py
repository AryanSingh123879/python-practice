"""#Question number 1
name=input("Enter ur Name:")
id=input("Enter ur id:")
sa=int(input("Enter ur salary:"))
#Question number 2
if sa<=25000:
  sa=sa+1000
  a={id:(name,sa)}
print(a)
#Question number 3
emp={1:("amam",25000),2:("suman",30000),3:("raman",36000)}
for i in emp.keys():
  if emp[i][1]<=25000:
    print({i:emp[i]})"""
#Question number 4
