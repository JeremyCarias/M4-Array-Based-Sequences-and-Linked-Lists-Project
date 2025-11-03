from stack  import  Stack  

class PostfixEvaluator:
    def __init__(self):
        self.stack = Stack()

    def evaluate(self, expression):  
        self.stack = Stack()
        tokens = expression.split()
        for token in tokens:
            if self.is_number(token):
                self.stack.push(float(token))
            else:
                b = self.stack.pop()
                a = self.stack.pop()
                result = self.apply_operator(a, b, token)
                self.stack.push(result)
        return self.stack.pop()
    
    def is_number(self, token):
        try:
            float(token)
            return True
        except ValueError:
            return False

    def apply_operator(self, a, b, operator):
        if operator == '+':
            return a + b
        elif operator == '-':
            return a - b
        elif operator == '*':
            return a * b
        elif operator == '/':
            if b == 0:
                raise ValueError("Division by zero")
            return a / b
        else:
            raise ValueError(f"Unknown operator: {operator}")