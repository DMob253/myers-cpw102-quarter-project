# Engineering Design Document


## Overview

[Provide a system-level explanation of:

- major components of your application and how they interact.
- data flow at a high level

A friend should be able to read this section and, at a glance, understand how the application works. ]

1. Vehicle Input: The program will ask the user to enter their vehicle's year, make, model, and current mileage. This information will be stored in variables and used throughout the program. I eventually want to store the info in a database using sqlite3

2. Maintenance Data: The program will contain a list of common maintenance items, such as oil changes, tire rotations, air filter replacements, and transmission services. Each maintenance item will have a mileage interval associated with it.

3. Maintenance Calculation: The user's current mileage will be compared with the mileage interval for each maintenance item. I'll have the program calculate the next mileage at which each service should be completed and how many miles until that service is due. The results will be returned to the user so they can see which maintenance services are coming up.

## System Diagrams

[This document must include one or more of the following:

- block diagram of your proposed functions and modules, including external libraries
- flowchart of logic for critical flows
- mockups of any program-driven user interfaces, if applicable]


## Technical Details


### Inputs

[What information will you take from the user? How will you take it (terminal, UI, file, ext)? What data types will you need to store user-entered information? ]

UFix! will collect vehicle information from the user through the terminal. The user inputs are:
Vehicle year: Integer (int)
Vehicle make: String (str)
Vehicle model: String (str)
Current mileage: Integer (int)

#### Handling bad inputs

[How will your app handle bad user inputs?] 

For integer inputs, a try/except statement will catch ValueError if they enter text or another value that can't be converted and a while loop will allow the program to continue requesting the correct input.

### Logic

[At a high level, describe the logic you will need to apply. What Python tools will you use to capture that logic? For loops, while loops, exceptions?] 

1. Functions for input, calculations, and output
2. A dictionary to store maintenance services and their mileage intervals
3. for loops to iterate through each maintenance item and perform the required calculations.
4. while loops to repeat prompts until the user provides valid input.
5. if/else statements to check whether input meets required conditions, such as mileage being zero or greater.
6. try/except

### Functions

[How will you break your flow of logic up into functions? Write some psuedo code for your `main()` function to show how your app will coordinate its duties.]

``` python
def main():
    """
    function calls go below here
    """
    year, make, model, mileage = get_vehicle()

    show_vehicle(year, make, model, mileage)

    check_maintenance(mileage)

    print("Thanks for using UFix!")

main()
```

### Libraries

[How can you leverage external libraries to:

- take advantage of functionality already written and tested by others?
- improve the performance, user experience, or features in your application?

All apps should leverage libraries. ]

I could use libraries to store and manage vehicle data; I am currently working on implementing SQL because I want to be able to recall this info for future app updates


### Output

[What exactly will you output to the user? Options could be:

- printing a report to the terminal at the end of a program
- repeatedly giving users updates on an iterative process
- creating a file based on user-entered data

1. The vehicle's year, make, model, and current mileage.
2. Each maintenance service stored in the dictionary.
3. The next mileage interval when each service will be due.
4. The number of miles remaining until each upcoming service.

If applicable, show an example output below:]

Your Vehicle
Year: 2005
Make: GMC
Model: Denali
Current Mileage: 253,000 miles

```
Upcoming Maintenance
Oil Change: Due at 255,000 miles(2,000 miles remaining)
Tire Rotation: Due at 255,000 miles(2,000 miles remaining)
Air Filter: Due at 255,000 miles(2,000 miles remaining)
Transmission Service: Due at 270,000 miles(17,000 miles remaining)

```