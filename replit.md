# Infix/Postfix Expression Evaluator

## Overview

This project is a Python-based mathematical expression processor that provides two core functionalities:

1. **Postfix Expression Evaluation** - Evaluates mathematical expressions written in postfix notation (Reverse Polish Notation)
2. **Infix to Postfix Conversion** - Converts standard mathematical expressions (infix notation) to postfix notation

The application uses a stack-based algorithm to perform both operations, demonstrating fundamental data structure concepts and expression parsing techniques. This is primarily an educational or utility tool for working with different mathematical notation systems.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Core Architecture Pattern

The project follows a **modular, class-based architecture** with clear separation of concerns:

- **Stack Data Structure** (`stack.py`) - Provides the fundamental data structure used by both the converter and evaluator
- **Postfix Evaluator** (`postfix_evaluator.py`) - Handles evaluation of postfix expressions
- **Infix Converter** (`infix_converter.py`) - Handles conversion from infix to postfix notation
- **Main Entry Point** (`main.py`) - Demonstrates usage with example expressions

### Design Decisions

**Stack Implementation**
- **Decision**: Implement a custom Stack class wrapping Python's built-in list
- **Rationale**: Provides a clean abstraction with standard stack operations (push, pop, peek, is_empty, size)
- **Benefits**: Encapsulates stack logic, prevents accidental misuse of list methods, provides clear error handling for empty stack operations

**Shunting Yard Algorithm for Conversion**
- **Decision**: Use the Shunting Yard algorithm for infix-to-postfix conversion
- **Rationale**: Industry-standard algorithm that efficiently handles operator precedence and parentheses
- **Implementation**: Uses operator precedence dictionary and stack-based token processing

**Token-Based Parsing**
- **Decision**: Use whitespace-delimited tokens for all expression parsing
- **Rationale**: Simplifies parsing logic and makes expressions unambiguous
- **Constraint**: Requires expressions to be properly spaced (e.g., "5 + 3" not "5+3")

**Stateless Evaluation Pattern**
- **Decision**: Reset stack for each new evaluation/conversion operation
- **Rationale**: Ensures each operation is independent and prevents state leakage between operations
- **Implementation**: Stack is recreated at the start of each `evaluate()` or `convert()` method

**Error Handling Strategy**
- **Decision**: Raise exceptions for invalid operations (empty stack operations, division by zero, mismatched parentheses)
- **Rationale**: Allows calling code to handle errors appropriately rather than silently failing
- **Coverage**: Handles empty stack access, division by zero, unknown operators, and mismatched parentheses

### Operator Support

**Supported Operations**
- Basic arithmetic: addition (+), subtraction (-), multiplication (*), division (/)
- Precedence levels: multiplication/division (higher), addition/subtraction (lower)
- Parentheses for grouping

**Limitations**
- No support for exponentiation, modulo, or advanced mathematical functions
- No support for unary operators (negative numbers must be pre-computed)
- Fixed precedence levels (not configurable)

### Data Flow

**Postfix Evaluation Flow**:
1. Split expression into tokens
2. For each token:
   - If number: push to stack
   - If operator: pop two operands, apply operation, push result
3. Final stack value is the result

**Infix Conversion Flow**:
1. Split expression into tokens
2. For each token:
   - If operand: add to output
   - If '(': push to stack
   - If ')': pop operators to output until '(' found
   - If operator: pop higher/equal precedence operators to output, then push current operator
3. Pop remaining operators to output

## External Dependencies

This project has **no external dependencies** beyond the Python standard library. All functionality is implemented using built-in Python features:

- **Python Standard Library**: Uses only built-in data types (list, dict, str, float) and exception handling
- **No package manager dependencies**: No requirements.txt or external packages needed
- **No database**: All operations are performed in-memory
- **No external APIs**: Self-contained computational logic
- **No third-party services**: Standalone application

This makes the project highly portable and easy to run in any Python 3.x environment without setup overhead.