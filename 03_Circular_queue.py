class CircularQueue:
    def __init__(self, max_size=5):
        self.queue = [None]*max_size
        self.max_size = max_size
        self.front = -1
        self.rear = -1

    def is_full(self):
        return (self.rear + 1) % self.max_size == self.front

    def is_empty(self):
        return self.front == -1

    def enqueue(self, value):
        if self.is_full():
            print("Queue is full")
            return
        if self.is_empty():
            self.front = 0
            self.rear = 0
            self.queue[self.rear] = value
        else:
            self.rear = (self.rear + 1) % self.max_size
            self.queue[self.rear] = value
        print(f"Enqueued {value}")

    def dequeue(self):
        if self.is_empty():
            print("Queue is empty")
            return None
        val = self.queue[self.front]
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.max_size
        return val

    def display(self):
        if self.is_empty():
            print("Queue is empty")
            return
        print("Queue elements:", end=' ')
        i = self.front
        while True:
            print(self.queue[i], end=' ')
            if i == self.rear:
                break
            i = (i + 1) % self.max_size
        print()


cq = CircularQueue()
cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.enqueue(40)
cq.enqueue(50)
cq.display()
print("Dequeued", cq.dequeue())
cq.display()
cq.enqueue(60)
cq.display()