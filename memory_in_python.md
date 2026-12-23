we are going to see how does the python manages the memory or basically allocate ram 
1. everthing is object to python 
2. python is  dyanmicaly typed language 

``` x =10 ```
``` y= x --> this would have same object point ```
``` x +=1 now this would point towards different object ```
``` z=10 ```


Eager evalution -->     when pythin see's [] it treat it as build command and allocate memory of a full list container in RAM 

Lazy evalution --> when pythin see's ()  it create a tiny state tracker object storing just the current position    

what all does this affect ?
1. List Allocation (O(N) Space Complexity): t allocates continuous memory chunks to hold 1,000,000 pointers to integer objects.
2. Generator Object Allocation (O(1) Space Complexity):A generator expression returns a lightweight generator object 
    Memory overhead is fixed: it only stores the bytecode instructions, variable references, and the frame pointer for tracking state.



YIELD FORM :
