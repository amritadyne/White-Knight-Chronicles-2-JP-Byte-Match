#!/bin/sh
# Everything a new agent session needs, in one run: the compiler and the
# original (cloud), the unpruned near-miss log, the near-miss groups, the
# baseline check and a summary of what is left. Run it once, in the
# background, on a clean checkout, and wait for it to finish:
#
#   sh tools/agent_start.sh [python]
#
# Leaves src/, config/ and progress/ as committed. Writes to build/:
#   check.log            the baseline (matched functions of this commit)
#   check_base.log       a copy of it, for tools/research/lost.sh
#   m_base.txt           the matched addresses (for the tools/research scripts)
#   check_unpruned.log   every lifted function's score (input of permute.py)
#   start/deltas.txt     near-misses grouped by instruction difference
#   start/nearmiss.txt   near-misses by first differing instruction
#   start/summary.txt    the numbers to read first
PY=${1:-python3}
cd "$(dirname "$0")/.." || exit 1
if [ -n "$(git status --porcelain -- src config progress)" ]; then
  echo "agent_start.sh: src/, config/ or progress/ has uncommitted changes; commit them first" >&2
  exit 1
fi
if [ ! -f orig/EBOOT.elf ] || [ ! -d tools/ppu-gcc/bin ]; then
  sh tools/cloud_setup.sh || exit 1
fi
# Pushes to main run the GitHub build's check first (tools/hooks/pre-push).
git config --get core.hooksPath > /dev/null || git config core.hooksPath tools/hooks
mkdir -p build/start
[ -f build/vtables.json ] || $PY tools/classes.py > /dev/null
sh tools/research/unpruned.sh "$PY" > build/start/unpruned.txt 2>&1
$PY tools/deltas.py build/check_unpruned.log > build/start/deltas.txt 2>&1
$PY tools/nearmiss.py build/check_unpruned.log > build/start/nearmiss.txt 2>&1
git checkout -q -- src config progress && git clean -fdq src/lift
$PY tools/check.py -v > build/check.log 2> build/check.err || { tail -3 build/check.err; exit 1; }
git checkout -q -- progress
cp build/check.log build/check_base.log
grep MATCH build/check.log | cut -c1-8 | sort -u > build/m_base.txt
{
  git log -1 --format='commit %h %s'
  tail -1 build/check.log
  $PY tools/research/remaining.py
  echo "largest near-miss groups (build/start/deltas.txt):"
  head -25 build/start/deltas.txt | cut -c1-160
} > build/start/summary.txt
cat build/start/summary.txt
