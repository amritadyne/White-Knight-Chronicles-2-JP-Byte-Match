# pipe.sh: full pipeline in /home/user/land, compared with build/check_base3.log
cd /home/user/land
sh tools/lift_all.sh python3 > build/la.out 2>&1
python3 tools/port_usa.py --write | tail -1
[ "$1" = nohk ] || { python3 tools/hkgen.py > build/hkgen.out 2>&1; tail -1 build/hkgen.out; }
git status --short src/hk | head -5
python3 tools/check.py -v > build/check.log
grep "functions match\|Error" build/la.out
grep "functions match" build/check.log
sh tools/research/lost.sh build/check_base3.log build/check.log | cut -c1-1500
