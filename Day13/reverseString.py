class Stack:
    def abc(self,str):
        revstr=""
        stack=[]
        for i in str:
            stack.append(i)
        while stack:
            revstr+=stack.pop()
        return revstr==str
obj=Stack()
a=obj.abc("madam")
if(a):
    print("Palindrome")
else:
    print("not palindrome")