# Bubble Sort
def bubble_sort(a):
    b = a.copy()
    count = 0

    for i in range(len(b) - 1):
        for j in range(len(b) - 1 - i):
            count += 1
            if b[j] > b[j + 1]:
                b[j], b[j + 1] = b[j + 1], b[j]

    print("\nBubble Sort")
    print("Method: Comparing adjacent elements")
    print("Sorted Array:", b)
    print("Total Comparisons:", count)

# Selection Sort
def selection_sort(a):
    b = a.copy()
    count = 0

    for i in range(len(b) - 1):
        min_index = i

        for j in range(i + 1, len(b)):
            count += 1
            if b[j] < b[min_index]:
                min_index = j

        b[i], b[min_index] = b[min_index], b[i]

    print("\nSelection Sort")
    print("Method: Selecting the smallest element")
    print("Sorted Array:", b)
    print("Total Comparisons:", count)


# Recursive Binary Search
def binary_search(a, low, high, key):
    if low > high:
        return -1, 0

    mid = (low + high) // 2

    if a[mid] == key:
        return mid, 1

    elif key < a[mid]:
        pos, count = binary_search(a, low, mid - 1, key)
        return pos, count + 1

    else:
        pos, count = binary_search(a, mid + 1, high, key)
        return pos, count + 1


# Main Program
a = list(map(int, input("Enter numbers: ").split()))

while True:
    print("\n1. Bubble Sort")
    print("2. Selection Sort")
    print("3. Binary Search")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        bubble_sort(a)

    elif choice == 2:
        selection_sort(a)

    elif choice == 3:
        b = a.copy()

        # Sort array using Bubble Sort
        for i in range(len(b) - 1):
            for j in range(len(b) - 1 - i):
                if b[j] > b[j + 1]:
                    b[j], b[j + 1] = b[j + 1], b[j]

        key = int(input("Enter element to search: "))
        pos, count = binary_search(b, 0, len(b) - 1, key)

        print("Sorted Array:", b)

        if pos == -1:
            print("Element not found")
        else:
            print("Element found at position:", pos + 1)

        print("Comparisons:", count)

    elif choice == 4:
        print("Program exited.")
        break

    else:
        print("Invalid choice. Try again.")
