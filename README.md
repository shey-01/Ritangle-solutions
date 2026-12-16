# Ritangle-solutions
A bit of code I wrote to solve a couple questions on the ritangle maths competition. 

Do not expect very good efficiency, I had limited time to write this and am not advanced whatsoever

Question 4: Essentially asked to find what the longest streak of "unique" dates is from Oct 2026 to the last day of the century. 
A unique date being one that has no repeated digits.

Eg. 12/04/56 is a unique date and 12/04/26 is not unique.

Question 24: A special date is one in which you turn abcdef days old (DOB being ab/cd/ef, leading zeros not counted)

Eg. The special date for someone born on 04/11/01 is the date they turn 4111 days old.
The special date for someone born on 10/04/10 is the day they turn 10410 years old.

We are given a special date and asked to find 3 birthdays that correspond with that special date.

The code for this cheaps out and uses the 2 digit format for years so centuries cannot be distinguished, however there was no need to use any other centuries for the question thankfully
