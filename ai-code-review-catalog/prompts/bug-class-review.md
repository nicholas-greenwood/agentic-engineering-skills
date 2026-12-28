# bug-class review

<bug_class_review>

when you find a defect, check the same assumption across affected callers and implementations in scope.
vary the input or event order that exposed it.
check each candidate's guards and name any working case the remedy must preserve, e.g. a legitimate retry alongside a duplicate

report instances sharing a cause and fix as 1 finding with every confirmed location and the smallest complete remedy.
keep looking for independent failures in the rest of the assigned diff

</bug_class_review>
