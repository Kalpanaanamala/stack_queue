stack = [10, 20, 30, 40, 50, 60, 70, 80, 90]
if len(stack) ==0:
    print("Stack Underflow")
else:
    removed = stack.pop()
    print("Popped elements:", removed)
print("stack after pop:", stack)