# Menu-Based Calculator

A simple Python calculator that shows a menu and keeps running until the user chooses to exit.

## Concepts Used
- **`while True` loop**: keeps showing the menu again and again
- **`if` / `elif` / `else`**: picks the operation from the user's choice
- **`break`**: stops the loop when the user picks Exit
- **`input()` with `int()` / `float()`**: reads the menu choice and the numbers

## Features
| Choice | Operation      |
|--------|----------------|
| 1      | Addition       |
| 2      | Subtraction    |
| 3      | Multiplication |
| 4      | Division       |
| 5      | Exit           |

## How It Works
1. Program prints the menu inside a `while True` loop.
2. User enters a choice (1–5).
3. If choice is `5`, program prints "calculator closed" and uses `break` to stop.
4. Otherwise user enters two numbers.
5. `if` / `elif` checks the choice and prints the result.
6. `else` handles an invalid choice.
7. Loop repeats and shows the menu again.

## How to Run
```
git clone https://github.com/GLB25112CN088/Menu-Based-Calculator.git
cd Menu-Based-Calculator
python calculator.py
```

## Sample Output
```
1.Add
2.Subtract
3.Multiply
4.Divide
5.Exit
enter your choice1
enter first number:10
enter second number:5
Result: 15.0
```

## Author
GLB25112CN088
