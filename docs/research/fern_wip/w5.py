# w5.py REGEX MAXSIZE N: current outcome of leaf_frame on functions of a failure
import sys,struct,collections,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); sys.path.insert(0,'tools')
import lab,lift; lab.init(); W=lab.W
S='/tmp/claude-0/s/551377546439/scratchpad/'; C=collections.Counter(); D=collections.defaultdict(list)
for l in open(S+'why5.txt'):
    if not re.search(sys.argv[1],l): continue
    a=int(l.split()[0],16); z=W['F'][a]
    if z>int(sys.argv[2]): continue
    w=struct.unpack(f'>{z//4}I',W['o'].read(a,z)); out=[]
    for ws in (w,lift.leaf_frame(w)):
        if ws is None: out.append('-'); continue
        lift.WHY=collections.Counter()
        try: r=lift._lift_shapes(a,ws,W['ar'])
        except lift.Fail as e: r=None; lift.WHY[str(e)]+=1
        out.append('OK' if r else next(iter(lift.WHY),'?')[:50])
    C[tuple(out)]+=1; D[tuple(out)].append((z,'%08x'%a))
for k,n in C.most_common(14): print(n,k,sorted(D[k])[:4])
