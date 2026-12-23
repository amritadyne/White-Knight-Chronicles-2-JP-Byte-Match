import sys,struct,collections,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); sys.path.insert(0,'tools')
import lab,lift; lab.init(); W=lab.W
S='/tmp/claude-0/s/551377546439/scratchpad/'; C=collections.Counter(); D=collections.defaultdict(list)
for l in open(S+'why5.txt'):
    if not re.search(sys.argv[1],l): continue
    a=int(l.split()[0],16); z=W['F'][a]
    if z>int(sys.argv[2]): continue
    w=struct.unpack(f'>{z//4}I',W['o'].read(a,z)); w=lift.alloca_frame(w) or w; seen=[]
    lift.WHY=collections.Counter()
    try: r=lift.lift(a,w,W['ar'])
    except lift.Fail as e: r=None
    for k in (['OK'] if r else list(lift.WHY)[:1]): C[k]+=1; D[k].append((z,'%08x'%a))
for k,n in C.most_common(24): print(n,k,sorted(D[k])[:4])
