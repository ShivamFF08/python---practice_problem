x=3.12
y=-93
z=98
import math
#result=round(x)  
#result=abs(y)
#result=pow(5,3)
#result=max(x,y,z)
#result=min(x,y)
#result=math.floor(x)  //round off lower value
#result=math.ceil(x)    //round off in upper value
r=float(input("enter the radius of circle: "))
circumference=2*math.pi*r
print(f"circumference:{round(circumference,2)}")