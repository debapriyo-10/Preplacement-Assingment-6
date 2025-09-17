class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class QueueLinkedList:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, data):
        new_node = Node(data)
        if self.rear is None:
            self.front = self.rear = new_node
            print(f"Enqueued {data}")
            return
        self.rear.next = new_node
        self.rear = new_node
        print(f"Enqueued {data}")

    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
            return None
        temp = self.front
        self.front = temp.next
        if self.front is None:
            self.rear = None
        return temp.data

    def display(self):
        if self.front is None:
            print("Queue is empty")
            return
        current = self.front
        print("Queue elements:", end=' ')
        while current:
            print(current.data, end=' ')
            current = current.next
        print()


q = QueueLinkedList()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()
print("Dequeued", q.dequeue())
q.display()