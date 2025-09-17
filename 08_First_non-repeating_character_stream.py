class Deque:
    def __init__(self, max_size=5):
        self.deque = [None] * max_size
        self.max_size = max_size
        self.front = -1
        self.rear = -1

    def is_full(self):
        return (self.front == 0 and self.rear == self.max_size - 1) or (self.front == self.rear + 1)

    def is_empty(self):
        return self.front == -1

    def insert_front(self, key):
        if self.is_full():
            print("Deque is full")
            return
        if self.is_empty():
            self.front = self.rear = 0
        elif self.front == 0:
            self.front = self.max_size - 1
        else:
            self.front -= 1
        self.deque[self.front] = key
        print(f"Inserted {key} at front")

    def insert_rear(self, key):
        if self.is_full():
            print("Deque is full")
            return
        if self.is_empty():
            self.front = self.rear = 0
        elif self.rear == self.max_size - 1:
            self.rear = 0
        else:
            self.rear += 1
        self.deque[self.rear] = key
        print(f"Inserted {key} at rear")

    def delete_front(self):
        if self.is_empty():
            print("Deque is empty")
            return
        print(f"Deleted {self.deque[self.front]} from front")
        if self.front == self.rear:
            self.front = self.rear = -1
        elif self.front == self.max_size - 1:
            self.front = 0
        else:
            self.front += 1

    def delete_rear(self):
        if self.is_empty():
            print("Deque is empty")
            return
        print(f"Deleted {self.deque[self.rear]} from rear")
        if self.front == self.rear:
            self.front = self.rear = -1
        elif self.rear == 0:
            self.rear = self.max_size - 1
        else:
            self.rear -= 1

    def display(self):
        if self.is_empty():
            print("Deque is empty")
            return
        print("Deque elements:", end=' ')
        i = self.front
        while True:
            print(self.deque[i], end=' ')
            if i == self.rear:
                break
            i = (i + 1) % self.max_size
        print()


d = Deque()
d.insert_rear(10)
d.insert_rear(20)
d.insert_front(5)
d.display()
d.delete_front()
d.display()
d.delete_rear()
d.display()