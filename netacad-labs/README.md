# Python practice labs

Short Python programs from Hocking College coursework. Each program practices a specific programming concept and includes runnable examples.

## Week 7: reusable functions

A function is a named set of steps that other code can call. These two labs practice giving a function an input and returning a result.

| Lab | Program | What it demonstrates |
| --- | --- | --- |
| 4.3.7 — Prime numbers | [`lab_4-3-7.py`](lab_4-3-7.py) | Tests whether a whole number is greater than one and divisible only by one and itself. |
| 4.3.8 — Fuel consumption | [`lab_4-3-8.py`](lab_4-3-8.py) | Converts fuel economy between liters per 100 kilometers and miles per US gallon. |

### Run the examples

With Python 3 installed, open a terminal in this folder and run:

```sh
python3 lab_4-3-7.py
python3 lab_4-3-8.py
```

The prime-number program calls `is_prime(num)` and prints the primes from 2 through 20. The function rejects numbers below 2 and checks possible divisors only through the number's square root.

The fuel program calls `liters_100km_to_miles_gallon(liters)` and `miles_gallon_to_liters_100km(miles)`. It uses 1 US gallon = 3.785411784 liters and 1 mile = 1609.344 meters. These examples expect positive fuel-economy inputs; they do not include input validation.

Both examples show how a small function can isolate a calculation or decision so the rest of a program can reuse it.

### AI assistance and scope

Both Week 7 programs were developed with AI assistance, as disclosed in their opening docstrings. They are learning examples. Their presence in this repository does not establish independent assessment performance or completion of a NetAcad module.

The [course syllabus](https://hocking.simplesyllabus.com/api2/doc-html/mbt0rzmh1) describes permitted learning support and requires instructor authorization for AI assistance on assessments. Assignment-specific instructions also apply.

### Module 4 evidence checklist

The Blackboard item **NetAcad Module 4 Completion — Sections & Module Test** requires genuine evidence from NetAcad:

1. Complete the required activities in sections 4.1 through 4.7: functions, parameters, return values, scopes, multi-parameter functions, tuples and dictionaries, and exceptions.
2. Complete required knowledge checks and the Module 4 test independently unless the instructor expressly authorizes assistance.
3. Capture the expanded Module 4 outline showing every required section complete.
4. Capture the actual Module 4 test result showing the score. At least one of the required screenshots must identify the learner.
5. Upload both screenshots to the correct Blackboard item and verify its submission confirmation.

This is a checklist of requirements, not a completion record. Submit screenshots containing account details or private scores through Blackboard rather than this public repository.
