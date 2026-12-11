# cisc-121-project

# Move-In Packing Priority
Data: a list of items/boxes (label, weight, fragility, priority). Define a single “priority score” rule.  
User action: sort items by priority score so the packing/unpacking order makes sense.  
App output: show the ordered packing list and visualize how items move into their final positions.    

The sorting algorithm I will be using is Merge Sort because it is stable, meaning list elements with the same values will maintain the same relative position to each other. This helps ensure that the priority of one box is not valued arbitrarily higher than another with the same metrics, but rather they remain in the priority positions they started in.

## Problem Breakdown & Computational Thinking

Decomposition: The smaller steps in my algorithm include reading package label, weight, fragility, and priority, and creating a dictionary with this data.  
Pattern Recognition: User inputs are stored by the program in an array, then sorted using counter variables, while statements, and if statements.   
Abstraction: The process of dividing the list into smaller pieces, sorting them, and merging them back together should be shown, but data collection process can be discarded.  
Algorithm Design: The user will input values using sliders that correspond to float values, the sorting will be done behind the scenes, and the sorted list will be output.

Flowchart:  
![flowchart](flowchart.png)

## Steps to Run

The user inputs values from 1-10 for weight and fragility, which determines the level of priority the boxes hold in the queue. The algorithm will then sort through all of the inputs and outputs a sorted list.

## Author & AI Acknowledgment

No AI was used in the making of this project
