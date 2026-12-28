#!/bin/sh
# measurements of record: nice'd, sequential, small
: > results.txt
for T in 1.500 2.000 2.269 2.600; do for L in 4 6 8 10 12 16; do for s in 1 2 3 4 5; do
  nice -n 19 ./ising $L $T 400000 $s >> results.txt
done; done; done
echo done > run_done.txt
