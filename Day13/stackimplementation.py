class Stack:
    def __init__(self):
        self.stack=[]
    def push(self,val):
        if len(self.stack)==5:
            return "stack overflow"
        else:
            self.stack.append(val)
            return ("pushed element",val)
    def pop(self):
        if not self.stack:
            return "Stack overflow"
        else:
            return self.stack.pop()
    def top(self):
        if not self.stack:
            return "Stack underflow"
        else:
            return self.stack[-1]
    def peek(self):
        if not self.stack:
            return "Stack underflow"
        else:
            return self.stack[-1]
stackobj=Stack()
print(stackobj.top())
element=[5,10,15,16,6]
for i in element:
    print(stackobj.push(i))
    print(stackobj.stack)

