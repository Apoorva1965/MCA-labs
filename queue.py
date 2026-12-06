class LinearQueue:

    def __init__(self, capacity):
        self.data = [None] * capacity
        self.capacity = capacity
        self.front = 0
        self.rear = -1

    def isEmpty(self):
        return self.front > self.rear

    def isFull(self):
        return self.rear == self.capacity - 1

    def enqueue(self, item):

        if self.isFull():
            print("Queue Overflow")
        else:
            self.rear += 1
            self.data[self.rear] = item
            print("Inserted Element:", item)

    def dequeue(self):

        if self.isEmpty():
            print("Queue Underflow")
        else:
            item = self.data[self.front]
            self.data[self.front] = None
            self.front += 1
            print("Deleted Element:", item)

    def peek(self):

        if self.isEmpty():
            print("Queue is Empty")
        else:
            print("Front Element:", self.data[self.front])

    def display(self):

        if self.isEmpty():
            print("Queue is Empty")
        else:
            print("Queue Elements:")

            for i in range(self.front, self.rear + 1):
                print(self.data[i])


class CircularQueue:

    def __init__(self, capacity):
        self.data = [None] * capacity
        self.capacity = capacity
        self.front = 0
        self.rear = -1
        self.count = 0

    def isEmpty(self):
        return self.count == 0

    def isFull(self):
        return self.count == self.capacity

    def enqueue(self, item):

        if self.isFull():
            print("Queue Overflow")
        else:
            self.rear = (self.rear + 1) % self.capacity
            self.data[self.rear] = item
            self.count += 1
            print("Inserted Element:", item)

    def dequeue(self):

        if self.isEmpty():
            print("Queue Underflow")
        else:
            item = self.data[self.front]
            self.data[self.front] = None
            self.front = (self.front + 1) % self.capacity
            self.count -= 1
            print("Deleted Element:", item)

    def peek(self):

        if self.isEmpty():
            print("Queue is Empty")
        else:
            print("Front Element:", self.data[self.front])

    def display(self):

        if self.isEmpty():
            print("Queue is Empty")
        else:
            print("Queue Elements:")

            for i in range(self.count):
                index = (self.front + i) % self.capacity
                print(self.data[index])


# Main Program

lq = LinearQueue(5)
cq = CircularQueue(5)

while True:

    print("\n----- QUEUE MENU -----")
    print("1. Linear Queue")
    print("2. Circular Queue")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 3:
        print("Exiting Program")
        break

    elif choice == 1:
        q = lq

    elif choice == 2:
        q = cq

    else:
        print("Invalid Choice")
        continue

    while True:

        print("\n----- QUEUE OPERATIONS -----")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Peek")
        print("4. Check Empty")
        print("5. Check Full")
        print("6. Display")
        print("7. Exit")

        ch = int(input("Enter your choice: "))

        if ch == 1:
            value = int(input("Enter element: "))
            q.enqueue(value)

        elif ch == 2:
            q.dequeue()

        elif ch == 3:
            q.peek()

        elif ch == 4:
            if q.isEmpty():
                print("Queue is Empty")
            else:
                print("Queue is Not Empty")

        elif ch == 5:
            if q.isFull():
                print("Queue is Full")
            else:
                print("Queue is Not Full")

        elif ch == 6:
            q.display()

        elif ch == 7:
            break

        else:
            print("Invalid Choice")
