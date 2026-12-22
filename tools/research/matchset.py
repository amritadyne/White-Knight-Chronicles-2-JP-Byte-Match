"""Print the addresses check.py counts as matched: the LAST result line for
each address in a `check.py -v` log (a later line for the same address
overrides an earlier MATCH)."""
import re, sys
last = {}
for l in open(sys.argv[1] if len(sys.argv) > 1 else 'build/check.log'):
    p = l.split()
    if len(p) >= 2 and re.fullmatch(r'[0-9a-f]{8}', p[0]) and p[1].endswith('%'):
        last[p[0]] = len(p) > 2 and p[2] == 'MATCH'
print('\n'.join(sorted(a for a, e in last.items() if e)))
