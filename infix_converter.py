from stack import Stack

class InfixToPostfixConverter:
    def __init__(self):
       self.stack = Stack()
       self.precedence = {'+': 1, '-': 1, '*': 2, '/': 2}

    def convert(self, expression):
        self.stack = Stack()
        output = []
        tokens = expression.split()
        for token in tokens:
            if token.isalnum(): 
                output.append(token)  
            elif token == '(':
                self.stack.push(token)    
            elif token == ')':
                while not self.stack.is_empty() and self.stack.peek() != '(':
                    output.append(self.stack.pop())
                if self.stack.is_empty():
                    raise ValueError("Mismatched parentheses: no matching '(' found")
                self.stack.pop() 

            else:
                while (not self.stack.is_empty() and self.stack.peek() != '(' 
                       and self.precedence.get(self.stack.peek(), 0) >= self.precedence[token]):
                    output.append(self.stack.pop())
                self.stack.push(token)
        while not self.stack.is_empty():
            output.append(self.stack.pop())
        return ' '.join(output)