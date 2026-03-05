#Infix(operators are going to be in between)-whenever the mathematical expression comes it executes
#Prefix(operators are going to be in start)
#Postfix(operators are going to be in end)
def postfix(exp):
    stack=[]
    for i in exp:
        if i.isdigit():
            stack.append(int(i))
        else:
            b=stack.pop()
            a=stack.pop()
            if i=='+':
                stack.append(a+b)
            elif i=='-':
                stack.append(a-b)
            elif i=='*':
                stack.append(a*b)
            elif i=='/':
                stack.append(a//b)
            elif i=='%':
                stack.append(a%b)
    return stack.pop()
print(postfix('23*54**9-'))
