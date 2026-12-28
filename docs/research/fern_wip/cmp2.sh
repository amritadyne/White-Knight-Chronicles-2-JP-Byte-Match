# cmp2.sh A B: B's differences from A, and the source that holds A
cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match
python3 -c "
import bat,difflib
print('\n'.join(list(difflib.unified_diff(bat.target('$1'),bat.target('$2'),n=1,lineterm=''))[2:${N:-60}]))"
grep -lE "$1" -r src include | head -3; grep -h "$1" config/symbols*.txt | head -2
