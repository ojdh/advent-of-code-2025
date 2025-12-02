We need to count how many times the dial ends up pointing to 0.

The dial always start at 50

Lxx -> subtract xx from the current number
Rxx -> Add xx from the current number

Essentially add xx, and write a parser/if statement that multiplies xx with -1 if L, else with 1
--- 

If number ends up being <0, we can add the number to 100
If number ends up being >99, we can subtract 100 from it

Easy enough to run it with a loop, keep a counter variable. At each step we need to check:

- If the number hits 0
- If >99
- If <0

---

For the last two cases, I could not have that if statement and just let the numbers cumulate and check if mod(number,100) is 0. I.e. if 100, 200, 300 ... or -100, -200, -300

This makes it easier, just loop through, run a check `xx % 100`. Add to the count. Return the count

Can't think of anything I can do to not loop...

---


