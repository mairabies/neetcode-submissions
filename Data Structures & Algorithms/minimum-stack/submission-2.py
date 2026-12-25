class MinStack:

    def __init__(self):
        self.minStack = []      # keeps track of the minimums at the i-th point
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

        if self.minStack:
            val = min(val, self.minStack[-1])
            
        self.minStack.append(val)          # this is now the min, js repurposed the val variable

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1]
        
    def getMin(self) -> int:
        return self.minStack[-1]