'''
stack is a data structure which is comonly used in algorithms such as 
'''
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
        self.size =0
    def push(self,data):
        new_node = Node(data)
        if self.top:
            new_node.next = self.top
            
        # set the created node to the tope
        self.top = new_node
        self.size += 1 
    def pop(self):
        if self.top is None:
            return None
        else:
            poped_node = self.top
            self.size -= 1 
            self.top = self.top.next
            poped_node.next = None
            return poped_node.data
    def display(self):
        if self.top :
            current_node = self.top
            while current_node:
                print(current_node.data)
                current_node = current_node.next
        else:
            print("The stack is empty")

stck1 = Stack()
stck1.push("First level")
stck1.push("Second level")
stck1.push("Third level")
print("display the elements of the stack")
stck1.display()
print("the size of stck1: ", stck1.size)
print(stck1.pop())
print("the size of stck1: ", stck1.size)
