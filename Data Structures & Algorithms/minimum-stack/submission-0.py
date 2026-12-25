class MinStack:

    def __init__(self):
        self.min = float("inf")
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        lastMin = float("inf")
        for i in self.stack:
            if i < lastMin:
                lastMin = i
        return lastMin