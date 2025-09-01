print('Enter a string of 2 numbers seperated by a space')
x=input()
parts=x.split()
li=[int(num) for num in parts]
k=li[0]
m=li[1]

def findmax(li):
    maximum=li[1]
    for i in li[2:]: :
        if(i>maximum):
            maximum=i
    return maximum          
        