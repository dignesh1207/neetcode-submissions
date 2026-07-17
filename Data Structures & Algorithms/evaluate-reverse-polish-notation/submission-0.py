class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = {"+", "-", "*", "/"}
        stack = []
        
        for x in tokens:
            if x not in operators:
                stack.append(int(x))
            else:
                b = stack.pop()
                a = stack.pop()
                if x == "+":
                    stack.append(a+b)
                elif x == "-":
                    stack.append(a-b)
                elif x == "*":
                    stack.append(a*b)
                elif x == "/":
                    stack.append(int(a/b))
        return stack.pop()                  
