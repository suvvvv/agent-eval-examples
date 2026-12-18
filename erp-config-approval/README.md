# Catching a wrong ERP configuration before a consultant approves it

A small, runnable example of the check I'd want in front of every configuration an agent proposes.

**The setup.** A procure-to-pay approval policy (requirements R1-R5 in `p2p.py`): one approval under 10,000 USD, the finance controller from 10,000, the CFO from 50,000, suppliers on hold blocked, and other currencies converted first. The correct policy is data, the way an agent would write it into a configuration workbook or the ERP itself.

**Two checks.**
- *Shallow*: the right approvers exist, in order, and the hold rule is switched on. This is roughly what a schema check or a quick review sees.
- *Scenarios*: eight orders written from the requirement, each at or next to a boundary it names (exactly 10,000, just under 50,000, an INR order worth 12,000 USD, a small order to a supplier on hold).

**Planted mistakes.** Seven realistic configuration errors: "more than" instead of "at least", a limit typed wrong, two limits swapped, currency conversion left off, the hold rule applied only above 10,000.

```
$ python3 mutate.py
planted mistake                                            shallow check   scenario check
10k limit written as 'more than' instead of 'at least'     missed          CAUGHT: R2 exactly 10k
50k limit written as 'more than'                           missed          CAUGHT: R3 exactly 50k
controller limit typed as 100,000                          missed          CAUGHT: R2 exactly 10k
CFO limit typed as 5,000                                   missed          CAUGHT: R1 just under 10k
currency conversion left off                               missed          CAUGHT: R5 EUR over 10k after conversion
hold rule on, but only checked above 10k                   missed          CAUGHT: R4 on hold, small
controller and CFO limits swapped                          missed          CAUGHT: R2 exactly 10k

caught: shallow 0/7, scenarios 7/7

With the exact-boundary scenarios removed:
  gets through: 10k limit written as 'more than' instead of 'at least'
  gets through: 50k limit written as 'more than'
```

**What it shows.**
1. Every planted mistake looks right to a shallow check. They only show up when you run the configuration on orders at the boundaries the requirement names.
2. Planting mistakes also grades the test suite. Remove the exact-boundary orders and two mistakes get through, and each survivor tells you which scenario is missing. That's how I'd decide a suite is good enough to gate an agent's change.
3. In a real implementation the scenarios run in the test environment the agent already writes to, and the result goes to the consultant with the change, so the approval is about evidence, not a diff.

This is the same idea as taskvet (github.com/suvvvv/taskvet), which plants small bugs in the reference solutions of AI coding benchmarks to check whether their tests would notice.
