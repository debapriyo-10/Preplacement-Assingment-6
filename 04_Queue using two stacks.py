class QueueUsingStacks:
    def __init__(self):
        self.stack1 = []
        self.stack2 = []

    def enqueue(self, value):
        self.stack1.append(value)
        print(f"Enqueued {value}")

    def dequeue(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        if not self.stack2:
            print("Queue is empty")
            return None
        return self.stack2.pop()

    def display(self):
        print("Queue elements:", end=' ')
        # stack2 reversed + stack1 order
        elements = self.stack2[::-1] + self.stack1
        if not elements:
            print("Queue is empty")
            return
        print(*elements)


q = QueueUsingStacks()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()
print("Dequeued", q.dequeue())
q.display()