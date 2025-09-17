
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class StackLinkedList:
    def __init__(self):
        self.top = None

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        print(f"Pushed {data}")

    def pop(self):
        if self.top is None:
            print("Stack is empty")
            return None
        data = self.top.data
        self.top = self.top.next
        return data

    def display(self):
        temp = self.top
        if temp is None:
            print("Stack is empty")
            return
        print("Stack elements:", end=' ')
        while temp:
            print(temp.data, end=' ')
            temp = temp.next
        print()

stack = StackLinkedList()
stack.push(10)
stack.push(20)
stack.push(30)
stack.display()
print("Popped", stack.pop())
stack.display()
