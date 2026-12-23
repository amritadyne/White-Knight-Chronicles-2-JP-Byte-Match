# sd.sh DIR ADDR...: differences of the best variant, swapped compares/adds left out
d=$1; shift; for a in "$@"; do r=$(python3 $S/tx.py $a "$d/${a}_*.cpp" 1); echo "== $r"; python3 $S/td.py $a $(echo $r | cut -d' ' -f2) | cut -c1-76 | grep -v nop | grep -n '^  \*' | python3 -c "
import sys,re
for l in sys.stdin:
    m=re.match(r'\d+:  \* (.*?)\s*\| (.*)',l); a,b=m[1].strip(),m[2].strip()
    f=lambda x:tuple([x.split(' ')[0]]+sorted(x.split(' ',1)[1].split(',')[-2:])) if ' ' in x else x
    if a and b and a.split()[0]==b.split()[0] and a.split()[0] in('cmplw','cmpw','add','fmuls','fadds','fcmpu') and f(a)==f(b): continue
    if re.match(r'b(lt|gt|le|ge)\b',a) and re.match(r'b(lt|gt|le|ge)\b',b): continue
    print(l.rstrip())" | head -${N:-24}; done
