# Recursive Visualization of the Collatz Sequence (Tkinter)


## Project Overview
This project was created to explore recursion, color generation, and object-oriented programming in Python.  
The program visualizes numerical behavior using a graphical diagram built with the Tkinter library.

It calculates the number of steps required for numbers in a given range to follow the **Collatz sequence** until they reach the stopping condition. The results are displayed as vertical lines whose height represents the number of recursive steps, while the color shade reflects the maximum value reached during the calculation.


## Purpose
The project was designed to practice several key programming concepts:

- recursive functions
- mathematical sequence processing
- graphical visualization with Tkinter
- programmatic color generation
- transitioning procedural code into object-oriented design

It demonstrates how numerical sequences can be represented visually and how recursion can be applied to iterative calculations.


## How the Program Works


### 1. Collatz Sequence Calculation
The program processes numbers in the range `0–999`.  
For each number `x`, it applies the Collatz rules recursively:

- if `x` is even → `x = x / 2`
- if `x` is odd → `x = 3x + 1`

Recursion continues until the value approaches 1. During execution, the program records:

- **steps** — total recursive calls for each number
- **delt** — maximum intermediate value reached

These values are then used for visualization.


### 2. Graphical Visualization
Visualization is implemented using the **Tkinter Canvas** widget. For each number:

- a vertical line is drawn
- **line height** corresponds to the number of recursive steps
- **line color** corresponds to the calculated value range

This creates a pattern where different numbers generate lines of varying heights and shades.


### 3. Object-Oriented Structure
The final version introduces a class:

**`Number`**

Attributes:

- `num` — the number being analyzed
- `steps` — number of recursive steps
- `delt` — maximum intermediate value

The class includes a method for drawing the line on the canvas.


## Technologies Used

- **Python**
- **Tkinter**
- recursion
- object-oriented programming


## Result
The program produces a diagram of 1000 vertical lines, each representing the behavior of a number in the Collatz sequence, visualized through line height and color intensity.