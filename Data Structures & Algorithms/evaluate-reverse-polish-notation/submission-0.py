class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        
        for char in tokens:
            if char == "+":
                b = stack.pop()  # 從最後面拿右運算元
                a = stack.pop()  # 從最後面拿左運算元
                stack.append(a + b)
            elif char == "-":
                b = stack.pop()
                a = stack.pop()
                stack.append(a - b)
            elif char == "*":
                b = stack.pop()
                a = stack.pop()
                stack.append(a * b)
            elif char == "/":
                b = stack.pop()
                a = stack.pop()
                stack.append(int(a / b))  # 向零截斷
            else:
                # 如果不是運算子，就是數字，把它放進 stack 的最後面
                stack.append(int(char))
                
        return stack[0]
        