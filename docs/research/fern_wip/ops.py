# ops.py LIST PATTERN: exact Fail texts, counted
import sys,struct,re; sys.path.insert(0,'tools'); from common import *; import lift
F=load_functions(); o=Original(); from collections import Counter,defaultdict
ar=lift.arity_finder(o,F); C=Counter(); ex=defaultdict(list)
for l in open(sys.argv[1]):
    if len(sys.argv)>3 and not re.search(sys.argv[3],l): continue
    a=int(l[:8],16); msgs=[]
    class F2(Exception):
        def __init__(s,*x): super().__init__(*x); msgs.append(str(x[0]))
    f0=lift.Fail; lift.Fail=F2
    try: r=lift.lift(a,struct.unpack(f'>{F[a]//4}I',o.read(a,F[a])),ar)
    except Exception as e: r=None
    lift.Fail=f0
    if r: continue
    for m in {m for m in msgs if re.search(sys.argv[2],m)}: C[m]+=1; ex[m].append((F[a],'%08x'%a))
for k,n in C.most_common(18): print(n,k,sorted(ex[k])[:3])
