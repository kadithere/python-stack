class Stack():
    def __init__(self):
        self.stack = []

    def push(self, data):
        self.stack.append(data)

    def pop(self):
        if len(self.stack) == 0:
            return "Stack is empty"
        else:
            return self.stack.pop()

    def peek(self):
        if len(self.stack) == 0:
            return "Stack is empty"
        else:
            return self.stack[-1]

    def is_empty(self):
        return len(self.stack) == 0

    def size(self):
        return len(self.stack)
    

    def mainmenu(self):
        while True:
            print("1. Push")
            print("2. Pop")
            print("3. Peek")
            print("4. Is Empty")
            print("5. Size")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                data = input("Enter data to push: ")
                self.push(data)
                print(f"{data} has been pushed to the stack.")
            elif choice == "2":
                popped_data = self.pop()
                print(f"{popped_data} has been popped from the stack.")
            elif choice == "3":
                peeked_data = self.peek()
                print(f"The top element is: {peeked_data}")
            elif choice == "4":
                if self.is_empty():
                    print("The stack is empty.")
                else:
                    print("The stack is not empty.")
            elif choice == "5":
                size = self.size()
                print(f"The size of the stack is: {size}")
            elif choice == "6":
                print("Exiting the program.")
                break
            else:
                print("Invalid choice. Please try again.")

if __name__ == "__main__":
    stack = Stack()
    stack.mainmenu()