import pandas as pd

# data = {"Name": ["Amit", "Ravi", "Sneha"], "Score": [85, 90, 88]}
# df = pd.DataFrame(data)

# print(df)
x=10
name="lokesh"
marks=[28,34,90,23]
student={"name":"lokesh","score":88}
print(student["name"])
age=20
if age >= 18 :
    print("valid")
else:
    print("no valid")
    
for i in range(5):
    print("hello",i)
def add(a,b):
    return  a+b
print(add(2,4))
    
f= open("test.txt","w")
f.write("hello datascience")
f.close()    
