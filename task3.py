def find_consecutive_sum(n):
    li=[]
    boole=0
    for i in range (n//2):
        if (i+1)+(i+2)+(i)==n:
            li.append(i)
            li.append(i+1)
            li.append(i+2)
            return li
    return None
    
while True :   
    print('Enter a number')
    x=input()
    x=int(x)
    
    res=find_consecutive_sum(x)
    if res==None:
        print("none")
    else:
        print(res)