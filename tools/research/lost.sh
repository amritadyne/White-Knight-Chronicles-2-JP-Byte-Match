#!/bin/sh
# Compare the MATCH lines of two check logs: which functions were lost,
# how many are new.   sh tools/research/lost.sh build/check_base.log build/check.log
t=${TMPDIR:-/tmp}/wkc2_lost.$$
grep MATCH "$1" | cut -c1-8 | sort -u > $t.a
grep MATCH "$2" | cut -c1-8 | sort -u > $t.b
echo lost: $(comm -23 $t.a $t.b)
echo new: $(comm -13 $t.a $t.b | wc -w)
rm -f $t.a $t.b
