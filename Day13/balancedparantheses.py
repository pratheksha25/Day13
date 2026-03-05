class Stack:
    def balancedparantheses(self,paran):
        stack=[]
        pair={'}':'{',']':'[',')':'('}
        for i in paran:
            if i in '({[':
                stack.append(i)
            elif i in '}])':
                if not stack and stack.pop() !=pair[i]:
                    return 0
        return stack==[]
obj=Stack()
a=obj.balancedparantheses("[{()]}")
if(a):
    print("Balanced")
else:
    print("Not Balanced")