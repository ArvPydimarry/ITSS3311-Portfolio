# A3 — Guess the Secret Number




## What it does




A command-line game that compares integer guesses against a fixed secret of 50, gives high/low hints, and counts attempts including the correct guess.




## How to run




From this project folder, with Python 3 installed:




```sh
python3 SecretNumberGuesser.py
```




Try 25, 75, then 50. Whole-number input is expected; non-integer input is not handled.




## Example run


![Guess the Secret Number terminal screenshot](run.png)




## Career Map discussion




**How do login systems implement attempt limits and account lockout?**

Login systems keep track of failed attempts, much like the counter in my guessing game. When the number of failed attempts reaches a set limit, the system can temporarily block further attempts or require additional verification. This makes it harder for someone to repeatedly guess a password or PIN. Unlike my game, a real login system should not give hints about which part of a password is correct.
