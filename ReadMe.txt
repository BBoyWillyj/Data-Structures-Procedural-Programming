📘 Introduction to Data Structures & Procedural Programming
🧮 Checkpoint Project
👤 Student Information
Name: Joshua Williams
Course: Introduction to Data Structures & Procedural Programming
Language Used: Python + Algorithm Pseudocode
Date: 15/4/2026

📌 Project Overview
This project contains solutions to two algorithmic problems using arrays, procedural programming concepts, nested loops, and functions/procedures.

The focus is on:
Array manipulation
Set operations using loops
Dot product computation
Determining orthogonality of vectors
Use of procedures and functions with different parameter passing techniques

🧠 Problem 1: Sum of Distinct Elements
📄 Problem Description

Given two sets of elements, compute the sum of all elements that are present in either set, but only count distinct elements once.

💡 Approach
Use arrays to represent both sets
Use nested loops to compare elements
Add only elements that are not duplicated in the other set

📌 Algorithm (Pseudocode)
FOR each element in set1
    IF element NOT in set2
        add to sum

FOR each element in set2
    IF element NOT in set1
        add to sum

⚙️ Complexity
Time Complexity: O(n × m)
Space Complexity: O(1) extra space (besides input arrays)

🧪 Example
Set 1: [3, 1, 7, 9]  
Set 2: [2, 4, 1, 9, 3]  

Distinct elements: [7, 2, 4]  
Output: 13

🧠 Problem 2: Dot Product & Orthogonality
📄 Problem Description
Compute the dot product of two vectors and determine if they are orthogonal.
Two vectors are orthogonal if:
Their dot product equals 0

💡 Approach
Represent vectors using arrays
Use a procedure/function to compute dot product
Use nested loops (in procedural version requirement)
Call procedure for multiple vector pairs

📌 Dot Product Formula
ps = Σ (v1[i] * v2[i])

⚙️ Procedure Version
Uses call by reference
Stores result in parameter ps

⚙️ Function Version
Returns computed dot product directly

🧪 Orthogonality Check
IF dot_product(v1, v2) = 0
    THEN vectors are orthogonal
ELSE
    not orthogonal

🔁 Parameter Passing Types Used
Call by value → vectors passed normally
Call by reference → result variable (ps) in procedure
Function return → alternative implementation

🧪 Sample Output
Distinct Sum: 13
Orthogonal
Not Orthogonal

🐍 Implementation

The full implementation is provided in the file:

📄 checkpoint.py

It includes:

Array-based solutions
Procedure implementation
Function implementation
Orthogonality checks
Example test cases

🧱 Concepts Used

✔ Arrays
✔ Nested loops
✔ Procedures
✔ Functions
✔ Call by reference
✔ Call by value
✔ Conditional logic
✔ Iteration