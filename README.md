---
title: Search Algorithm Race
emoji: 👀
colorFrom: pink
colorTo: purple
sdk: gradio
sdk_version: 6.1.0
app_file: app.py
pinned: false
license: apache-2.0
short_description: Binary Search and Linear Search to Find Target Value
---

# Search Algorithm Race  
*CISC 121 – Final Project*

---

## Demo Video / GIF / Screenshot of Test

(Add screenshots, demo GIF, or short video here)

---

## Problem Breakdown & Computational Thinking

### Chosen Algorithm: Searching Algorithm

For this project, Linear Search and Binary Search were chosen as the algorithms. These two algorithms are used to solve the same problem - locating a target value in a list - but use different type of search algorithms (strategy) to do so. Linear Search examines each element sequentially, making it simple to understand and applicable to any list (sorted or unsorted). Binary Search, in contrast, operates on a sorted list and repeatedly divides the search space in half, demonstrating a potentially more efficient approach.  

By visualizing both searches side-by-side, the app highlights how problem constraints (such as requiring sorted data, or having the target value not present in the list) influence performance and efficiency. The comparison allows the users to better understand the two different searching algorithms and have a clear understanding of the steps involved in the searching algorithms.  

Selection Sort was used as a simple preprocessing step to sort the list so that Binary Search could be applied correctly. Sorting is not the focus of this project. Selection Sort was chosen because it is easy to understand, straightforward to implement, and suitable for small input sizes like the user inputted integer list.

---

### Decomposition

#### What Is the Program Trying To Do?
- This program has the app take a list of integers and a target value from the user  
- The program will run a Linear Search and Binary Search algorithm on the list  
- The list must be sorted first → so binary search methods can be correctly applied  
- Separate sorting function  
- And will output weather the target was found in the list  
- How many comparisons each algorithm used  
- Step-by-step trace of both algorithms  
- Chooses which searching algorithm is more efficient for finding the target value in the list  
- Binary Search or Linear Search  

---

### Inputs
- Accept a list of integers from the user as a single text string  
- Accept a target value from user as a text string (that is the value being searched for in the list)  
- Validate both inputs then convert the target string into an integer value  
- Convert the list string into a python list of integers  
- Validating the inputs will be a separate function  

---

### Outputs

**Binary Search**
- Each comparison made with clear step-by-step messages  
- The number of comparisons ordered (number of steps)  
- If target value not found in the list output that as a message to user  

**Linear Search**
- Each comparison made with clear step-by-step messages  
- Start at index 0 in the list  
- If target value found output that index  
- The number of steps outputted to user  

The number of steps for searching using binary search and linear search are compared.  
The searching method with fewer steps is the most effective searching method for finding the target value in the list.

---

### Prepared Data / Values
- Before running both searching algorithms the user inputs must be prepared to avoid errors and have valid comparable data  
- The user inputted target value must be converted into an integer type so it can be comparable with the list and (=/</>) symbols can successfully be used  
- The user inputted list of integers must be first checked as proper inputted values  
- Then converted to integer values  
- Then the list must be sorted from least to greatest values (this must be done so that binary search methods can be applied correctly)  

---

### Constraints and Validating User Input
- The user inputted list must not be empty and list values must either be separated by commas or spaces  
- Every element in the list must be a valid integer  
- If invalid input is detected the user must reinput a new list  
- The user inputted target value must be provided and must be a valid integer value  
- The target value does not necessary have to be in the users list  

---

### Pattern Recognition

#### Structural Patterns

**Linear Search**
- Start at the top of the list (index 0) and check one by one until you find the target value  
- If item is at the end you must check every index  
- Sequentially check each element of the list until finds target value  
- Uses a loop that sequentially checks/compares elements in the list with the target value  

**Binary Search**
- Repeatedly divides the search interval in half until target value found  
- Compare with target value with the value halfway in the list  
- Uses a loop that repeats the search range updating the low, high, and mid value  

---

#### Input and Output Patterns
- Loop will repeatedly ask user for valid input until that constraints are met for user input (target value and integer list)  
- The step-by-step searching algorithm will be outputted and repeated for each step following a basic explanation pattern for both searching patterns  

---

### Abstraction

#### User Interactions
- User will type the list of integers into a clear prompt location and will select the icon NEXT  
- Page will not move onto target input until integer list is verified as valid  
- Searching will not begin until the target value is verified  
- User initiates searching with a single button click  
- A clear summary of results is displayed after both searching algorithms complete  

---

#### Decisions Automated by the Program
- Automatically validates user input and prompts re-entry  
- Automatically sorts the integer list  
- Automatically counts comparisons for each algorithm  
- Automatically chooses the more efficient searching algorithm  

---

#### Usability
- Inputs are simple and have clear instructions  
- Output is clearly separated:
  - Linear Search steps  
  - Binary Search steps  
  - Summary comparison  
- Descriptive error messages are shown when invalid input is given  

---

## Algorithm Design

### Input
- `integer_list`: list of integers entered as a single text string  
- `target_value`: integer to be searched for  

---

### Processing
- Input validation and preparation  
- Convert inputs into integers  
- Sort list using Selection Sort  
- Execute Linear Search  
- Execute Binary Search  
- Compare number of comparisons  

---

##Charlotte Pickersgill
##CISC 121 - Final Project