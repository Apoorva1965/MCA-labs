class Array:
    def __init__(self, capacity):
        self.data = [None] * capacity   # fixed-size storage
        self.capacity = capacity
        self.size = 0                   # number of elements stored

    def display(self):
        text = ""
        for i in range(self.size):
            text += str(self.data[i])
            if i < self.size - 1:
                text += ", "
        print("[" + text + "]")

    def traverse(self):
        if self.size == 0:
            print("Array is empty")
            return
        for i in range(self.size):
            print(self.data[i])          # prints only the value

    def insert(self, pos, value):
        if self.size == self.capacity:
            print("Array is full")
            return
        if pos < 0 or pos > self.size:
            print("Invalid position")
            return
        # shift elements to the right to make space
        for i in range(self.size, pos, -1):
            self.data[i] = self.data[i - 1]
        self.data[pos] = value
        self.size += 1
        print("Inserted")

    def delete(self, pos):
        if pos < 0 or pos >= self.size:
            print("Invalid position")
            return
        removed = self.data[pos]
        # shift elements to the left to fill the gap
        for i in range(pos, self.size - 1):
            self.data[i] = self.data[i + 1]
        self.data[self.size - 1] = None
        self.size -= 1
        print("Deleted:", removed)

    def update(self, pos, value):
        if pos < 0 or pos >= self.size:
            print("Invalid position")
            return
        old = self.data[pos]
        self.data[pos] = value
        print("Replaced", old, "with", value)

    def linear_search(self, key):
        for i in range(self.size):
            if self.data[i] == key:
                return i
        return -1

    def binary_search(self, key):
        low = 0
        high = self.size - 1
        while low <= high:
            mid = (low + high) // 2
            if self.data[mid] == key:
                return mid
            elif self.data[mid] < key:
                low = mid + 1
            else:
                high = mid - 1
        return -1


def show_result(index):
    if index == -1:
        print("Not found")
    else:
        print("Found at index", index)


def show_menu():
    print("\n----- MENU -----")
    print("1. Insert")
    print("2. Delete")
    print("3. Update")
    print("4. Traverse")
    print("5. Linear Search")
    print("6. Binary Search (array must be sorted)")
    print("7. Exit")


# ---------------- main program ----------------
capacity = int(input("Enter array capacity: "))
arr = Array(capacity)

while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        pos = int(input("Enter position: "))
        value = int(input("Enter value: "))
        arr.insert(pos, value)
        arr.display()

    elif choice == "2":
        pos = int(input("Enter position to delete: "))
        arr.delete(pos)
        arr.display()

    elif choice == "3":
        pos = int(input("Enter position to update: "))
        value = int(input("Enter new value: "))
        arr.update(pos, value)
        arr.display()

    elif choice == "4":
        arr.traverse()

    elif choice == "5":
        key = int(input("Enter value to search: "))
        show_result(arr.linear_search(key))

    elif choice == "6":
        key = int(input("Enter value to search: "))
        show_result(arr.binary_search(key))

    elif choice == "7":
        print("Exiting...")
        break

    else:
        print("Invalid choice, try again")
