# When 97.5% tagging accuracy still gets the revenue at risk wrong

A small, runnable example of an eval bar that is "measurable and enforced" for feedback tagging.

**The setup.** A synthetic gold set of 40 feedback items (`data.py`), each with its correct leaf themes in a two-level taxonomy, an account with annual contract value, and a thread. From the tags, `metrics.py` computes what customers act on: bug alerts (a bug theme in 3+ distinct threads), revenue at risk for a theme, and churn-risk accounts.

**Two bars for accepting a tagger's output.**
- *Accuracy*: exact-match accuracy of at least 90% on the gold set, a common release bar.
- *Decision eval* (`evals.py`): every slice the taxonomy is known to get wrong (negation, multi-theme, same thread, non-English) scores 100%, and the alerts, revenue at risk and churn-risk accounts match the ones the gold tags give.

**Planted tagging mistakes.** Six that real taggers make: "no longer crashes" read as a crash, a second theme dropped, a churn signal tagged as a plain bug, German feedback left untagged, a thread follow-up counted as a new theme, "SSO works fine now" read as an SSO bug.

```
$ python3 mutate.py
planted tagging mistake                              accuracy  90% bar   decision eval
'no longer crashes' tagged as an export crash         97.5%   passes    CAUGHT: export crash ARR: 650000 instead of 570000
second theme dropped on multi-theme feedback          95.0%   passes    CAUGHT: slice 'multi-theme' wrong on item(s) [9, 13]
churn signal tagged as plain bug                      97.5%   passes    CAUGHT: churn-risk accounts: ['hooli'] instead of ['hooli', 'umbrella']
German feedback left untagged                         97.5%   passes    CAUGHT: export crash ARR: 420000 instead of 570000
follow-up in the same thread tagged as a new theme    97.5%   passes    CAUGHT: slice 'same thread' wrong on item(s) [2]
'SSO works fine now' tagged as an SSO bug             97.5%   passes    CAUGHT: slice 'negation' wrong on item(s) [17]

caught: 90% accuracy bar 0/6, decision eval 6/6

Grading the eval set: drop the 'negation' slice and the decision checks, keep only slice scores:
  gets through: 'no longer crashes' tagged as an export crash
  gets through: 'SSO works fine now' tagged as an SSO bug
```

**What it shows.**
1. Every mistake keeps accuracy at 95-97.5%, so a 90% bar ships all of them. The damage is in the decisions: $80K of revenue at risk that isn't real, a $150K account missing from it, an at-risk account missing from the churn list.
2. Planting mistakes also grades the eval set. Drop the negation examples and both negation mistakes get through; each survivor names the slice the eval set is missing. That's how I'd decide an eval set built from real feedback is ready to gate a release.
3. With per-tenant taxonomies, the same check runs per tenant: a tenant's own slices and its own decision numbers.

The data is synthetic and small on purpose. The same idea is behind taskvet (github.com/suvvvv/taskvet), which plants small bugs in the reference solutions of AI coding benchmarks to check whether their tests would notice.
