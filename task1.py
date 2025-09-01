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
