#counting logic
class Stack:
    def isValid(self,paran):
        count=0
        for i in paran:
            if i=='(':
                count+=1
            elif i==')':
                count-=1
            if count < 0:
                return 0
        return count == 0
obj=Stack()
a=obj.isValid("((()))")
if(a):
    print("valid")
else:
    print("invalid")