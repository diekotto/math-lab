#!/bin/bash
# factor 2^d-1 for d=1..110 and report squares of primes >= 11
for d in $(seq 1 110); do
  n=$(python3 -c "print(2**$d-1)")
  gfactor "$n" | python3 -c "
import sys,collections
line=sys.stdin.read().split(':')[1].split()
c=collections.Counter(int(x) for x in line)
bad=[p for p,e in c.items() if p>=11 and e>=2]
print($d, 'BAD' if bad else 'ok', bad)
"
done
