from stack  import  Stack  

class PostfixEvaluator:
    def __init__(self):
        self.stack = Stack()

    def evaluate(self, expression):  
        tokens = expression.split()
        for token in tokens:
            if token.isdigit():
                self.stack.push(int(token))
            else:
                b = self.stack.pop()
                a = self.stack.pop()
                result = self.apply_operator(a, b, token)
                self.stack.push(result)
        return self.stack.pop()

    def apply_operator(self, a, b, operator):
        if operator == '+':
            return a + b
        elif operator == '-':
            return a - b
        elif operator == '*':
            return a * b
        elif operator == '/':
            return a / b
        else:
            raise ValueError(f"Unknown operator: {operator}")