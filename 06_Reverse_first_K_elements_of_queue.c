#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    int priority;
    struct Node* next;
};

struct Node* newNode(int d, int p) {
    struct Node* temp = (struct Node*)malloc(sizeof(struct Node));
    temp->data = d;
    temp->priority = p;
    temp->next = NULL;
    return temp;
}

void push(struct Node** head, int d, int p) {
    struct Node* start = *head;

    struct Node* temp = newNode(d, p);

    if (*head == NULL || (*head)->priority > p) {
        temp->next = *head;
        *head = temp;
    } else {
        while (start->next != NULL && start->next->priority <= p) {
            start = start->next;
        }
        temp->next = start->next;
        start->next = temp;
    }
    printf("Inserted data %d with priority %d\n", d, p);
}

int pop(struct Node** head) {
    if (*head == NULL) {
        printf("Priority queue is empty\n");
        return -1;
    }
    struct Node* temp = *head;
    int val = temp->data;
    *head = (*head)->next;
    free(temp);
    return val;
}

void display(struct Node* head) {
    if (head == NULL) {
        printf("Priority queue is empty\n");
        return;
    }
    printf("Priority Queue elements (data:priority): ");
    while (head != NULL) {
        printf("(%d:%d) ", head->data, head->priority);
        head = head->next;
    }
    printf("\n");
}

int main() {
    struct Node* pq = NULL;
    push(&pq, 10, 2);
    push(&pq, 20, 1);
    push(&pq, 30, 3);
    display(pq);
    printf("Popped %d\n", pop(&pq));
    display(pq);
    return 0;
}