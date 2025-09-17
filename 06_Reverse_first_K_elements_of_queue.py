class Node:
    def __init__(self, data, priority):
        self.data = data
        self.priority = priority
        self.next = None

class PriorityQueue:
    def __init__(self):
        self.head = None

    def push(self, data, priority):
        new_node = Node(data, priority)
        if self.head is None or self.head.priority > priority:
            new_node.next = self.head
            self.head = new_node
            print(f"Inserted data {data} with priority {priority}")
            return
        temp = self.head
        while temp.next and temp.next.priority <= priority:
            temp = temp.next
        new_node.next = temp.next
        temp.next = new_node
        print(f"Inserted data {data} with priority {priority}")

    def pop(self):
        if self.head is None:
            print("Priority queue is empty")
            return None
        data = self.head.data
        self.head = self.head.next
        return data

    def display(self):
        temp = self.head
        if temp is None:
            print("Priority queue is empty")
            return
        print("Priority Queue elements (data:priority): ", end="")
        while temp:
            print(f"({temp.data}:{temp.priority})", end=" ")
            temp = temp.next
        print()


pq = PriorityQueue()
pq.push(10, 2)
pq.push(20, 1)
pq.push(30, 3)
pq.display()
print("Popped", pq.pop())
pq.display()