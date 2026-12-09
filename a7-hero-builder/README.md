# A7 — Hero Builder Part 3




## What it does




Simulates randomized sword battles with a level-based damage bonus, calculates total and average damage, and checks experience-based level progression. Validates level and round input, falls back to a guest for missing or malformed save files, and runs four built-in assertion test functions before the battle.




## How to run




From this project folder, with Python 3 installed:




```sh
python3 hero_builder_part3.py
```




Try level 0, then 5, then -1, then 3 rounds. No save file is needed. Random damage varies each run. Optional hero_save.txt must contain four comma-separated fields; use fictional data only.




## Example run


![Hero Builder Part 3 terminal screenshot](run.png)


## Career Map discussion




**When should code raise an exception, and when should it use an assertion?**

Exceptions are useful when a program encounters a problem it needs to handle, such as invalid user input or a missing file. In my Hero Builder, I handle invalid levels and rounds with exceptions so the user can try again. Assertions check assumptions inside the program, such as whether total damage is nonnegative. In production software, that distinction helps developers handle expected errors while using tests to catch programming mistakes.



