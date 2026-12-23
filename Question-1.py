class accessories:
    def __init__(self,x):
        self.x=x
        
    def __add__(self,obj):
        if isinstance(self.x,int):
            return self.x+obj.x
        else:
            return self.x+obj.x
            
a=int(input())
b=int(input())
c=input()
d=input()
print("Rate is :",a+b)
print("accessories are: ",c+d)
