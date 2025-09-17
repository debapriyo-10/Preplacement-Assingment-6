from collections import deque

class StackUsingTwoQueues:
    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self, x):
        self.q1.append(x)
        print(f"Pushed {x}")

    def pop(self):
        if not self.q1:
            print("Stack is empty")
            return None
        while len(self.q1) > 1:
            self.q2.append(self.q1.popleft())
        popped = self.q1.popleft()
        self.q1, self.q2 = self.q2, self.q1
        print(f"Popped {popped}")
        return popped

    def display(self):
        print("Stack elements (top at right):", list(self.q1))

stack = StackUsingTwoQueues()
stack.push(10)
stack.push(20)
stack.push(30)
stack.display()
stack.pop()
stack.pop()
stack.pop()
stack.pop()