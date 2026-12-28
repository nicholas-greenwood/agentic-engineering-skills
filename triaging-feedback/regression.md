## before the first push and after a defect

pick the assumption most likely to break. start with a working control and the shortest repro. prove each extra case catches a different failure

- for state changes, pause the read or write in flight. vary 1 intervening event at a time, such as another edit, switching records, losing access or leaving and returning. settle it late, including a rejected write. assert what survives on screen and in storage
- for parsing, ranking or presence rules, put competing values in the same fixture and vary their order or representation
- table-test the variants once where the rule lives. replay the original repro through sibling callers and add only their distinct risks. keep the checks together and inside the scope of the change
