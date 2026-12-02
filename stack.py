class Stack:

    def __init__(self, capacity):
        self.data = [None] * capacity
        self.top = -1
        self.capacity = capacity

    def isEmpty(self):
        return self.top == -1

    def isFull(self):
        return self.top == self.capacity - 1

    def push(self, item):

        if self.isFull():
            print("Stack Overflow")
        else:
            self.top += 1
            self.data[self.top] = item

    def pop(self):

        if self.isEmpty():
            print("Stack Underflow")
            return None
        else:
            item = self.data[self.top]
            self.data[self.top] = None
            self.top -= 1
            return item

    def peek(self):

        if self.isEmpty():
            print("Stack is Empty")
            return None
        else:
            return self.data[self.top]

    def display(self):

        if self.isEmpty():
            print("Stack is Empty")
        else:
            print("Stack Elements:")

            for i in range(self.top + 1):
                print(self.data[i])


def isBalanced(expr):

    s = Stack(100)

    for ch in expr:

        if ch == '(' or ch == '[' or ch == '{':
            s.push(ch)

        elif ch == ')' or ch == ']' or ch == '}':

            if s.isEmpty():
                return 0

            top = s.pop()

            if ch == ')' and top != '(':
                return 0
            elif ch == ']' and top != '[':
                return 0
            elif ch == '}' and top != '{':
                return 0

    if s.isEmpty():
        return 1
    else:
        return 0


def evaluatePostfix(expr):

    tokens = expr.split()

    s = Stack(100)

    for token in tokens:

        if token == '+' or token == '-' or token == '*' or token == '/' or token == '^':

            if s.top < 1:
                print("Error: Missing Operand")
                return

            b = s.pop()
            a = s.pop()

            if token == '+':
                result = a + b

            elif token == '-':
                result = a - b

            elif token == '*':
                result = a * b

            elif token == '/':
                if b == 0:
                    print("Error: Division by Zero")
                    return
                result = a / b

            elif token == '^':
                result = a ** b

            s.push(result)

        else:
            try:
                number = int(token)
                s.push(number)

            except ValueError:
                print("Error: Invalid Token")
                return

    if s.top == 0:
        print("Postfix Result:", s.pop())
    else:
        print("Error: Too Many Operands")


s = Stack(10)


while True:

    print("\n--- STACK MENU ---")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Check Empty")
    print("5. Check Full")
    print("6. Display")
    print("7. Parenthesis Matching")
    print("8. Postfix Evaluation")
    print("9. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        value = input("Enter element: ")
        s.push(value)

    elif choice == 2:
        value = s.pop()

        if value is not None:
            print("Popped Element:", value)

    elif choice == 3:
        value = s.peek()

        if value is not None:
            print("Top Element:", value)

    elif choice == 4:
        if s.isEmpty():
            print("Stack is Empty")
        else:
            print("Stack is Not Empty")

    elif choice == 5:
        if s.isFull():
            print("Stack is Full")
        else:
            print("Stack is Not Full")

    elif choice == 6:
        s.display()

    elif choice == 7:
        expr = input("Enter expression: ")

        result = isBalanced(expr)

        if result == 1:
            print("Parentheses are Balanced")
        else:
            print("Parentheses are Not Balanced")

    elif choice == 8:
        expr = input("Enter postfix expression: ")
        evaluatePostfix(expr)

    elif choice == 9:
        print("Exiting Program")
        break

    else:
        print("Invalid Choice")
