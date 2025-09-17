#include <stdio.h>
#include <stdlib.h>

#define MAX 100

int stack1[MAX], stack2[MAX];
int top1 = -1, top2 = -1;

void push1(int x) {
    if (top1 == MAX - 1) {
        printf("Stack1 overflow\n");
        return;
    }
    stack1[++top1] = x;
}

int pop1() {
    if (top1 == -1) {
        return -1; // empty
    }
    return stack1[top1--];
}

void push2(int x) {
    if (top2 == MAX - 1) {
        printf("Stack2 overflow\n");
        return;
    }
    stack2[++top2] = x;
}

int pop2() {
    if (top2 == -1) {
        return -1; // empty
    }
    return stack2[top2--];
}

void enqueue(int x) {
    push1(x);
    printf("Enqueued %d\n", x);
}

int dequeue() {
    if (top2 == -1) {
        while (top1 != -1) {
            int val = pop1();
            push2(val);
        }
    }
    int val = pop2();
    if (val == -1) {
        printf("Queue is empty\n");
    }
    return val;
}

void display() {
    if (top1 == -1 && top2 == -1) {
        printf("Queue is empty\n");
        return;
    }

    printf("Queue elements: ");

    for (int i = top2; i >= 0; i--) {
        printf("%d ", stack2[i]);
    }

    for (int i = 0; i <= top1; i++) {
        printf("%d ", stack1[i]);
    }

    printf("\n");
}

int main() {
    enqueue(10);
    enqueue(20);
    enqueue(30);
    display();
    printf("Dequeued %d\n", dequeue());
    display();
    return 0;
}