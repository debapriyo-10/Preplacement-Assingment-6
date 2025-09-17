#include <stdio.h>
#include <stdlib.h>

#define MAX 100

int queue1[MAX], queue2[MAX];
int front1 = 0, rear1 = 0;
int front2 = 0, rear2 = 0;

int isEmpty1() { return front1 == rear1; }
int isEmpty2() { return front2 == rear2; }

void enqueue1(int x) {
    queue1[rear1++] = x;
}

int dequeue1() {
    return queue1[front1++];
}

void enqueue2(int x) {
    queue2[rear2++] = x;
}

int dequeue2() {
    return queue2[front2++];
}

void push(int x) {
    enqueue1(x);
    printf("Pushed %d\n", x);
}

int pop() {
    if (isEmpty1()) {
        printf("Stack is empty\n");
        return -1;
    }

    while (rear1 - front1 > 1) {
        int val = dequeue1();
        enqueue2(val);
    }
    int popped = dequeue1();

    // Swap queues
    int *tempQueue;
    tempQueue = queue1; queue1 = queue2; queue2 = tempQueue;

    int tempFront = front1; front1 = front2; front2 = tempFront;
    int tempRear = rear1; rear1 = rear2; rear2 = tempRear;

    printf("Popped %d\n", popped);
    return popped;
}

int main() {
    push(10);
    push(20);
    push(30);
    pop();
    pop();
    pop();
    pop(); // extra pop to check empty case
    return 0;
}