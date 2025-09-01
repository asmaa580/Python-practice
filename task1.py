li=[]

def findmin(li):
    minimum=li[0]
    for i in li:
        if i<minimum:
            minimum=i
    return minimum    

def findmax(li):
    maximum=li[0]
    for i in li:
        if i>maximum:
            maximum=i
    return maximum    
print("Enter no of values you want and press done when you are done")
while True:
    x = input()
    if x.lower() == "done":
        break
    li.append(float(x))

print(li)
y=findmin(li)
z=findmax(li)
print(z-y)
