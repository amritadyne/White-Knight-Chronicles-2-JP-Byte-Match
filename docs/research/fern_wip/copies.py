# copies.py OUT ADDR:FORM,FORM ... | -b BEAM.txt : replay a representative's forms on every copy of it (copyg's shape)
import sys,re,struct,collections,pickle; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from near import *
F_=load_functions(); o=Original(); m={int(l[:8],16) for l in open('/home/user/land/build/check.log') if re.search(r'\bMATCH\b',l)}
def sh(x):
    op=x>>26
    if op==18: return op<<26|x&3
    if op in(32,14) and x>>16&31==2: return x&0xffff0000
    if op in(14,32,36,34,40,44,38,48,52,50,54,58,62) and x>>16&31!=1: return x&0xffff0000
    return x
J={}
if sys.argv[2]=='-b':
    for l in open(sys.argv[3]):
        q=re.match(r'(\w{8}) \d+ .* -> 0 .*\[(.*)\]',l)
        if q: J[int(q[1],16)]=q[2].split()
else:
    for x in sys.argv[2:]: a,f=x.split(':'); J[int(a,16)]=f.split(',')
key=lambda a: tuple(sh(x) for x in struct.unpack(f'>{F_[a]//4}I',o.read(a,F_[a])))
R_={key(a):a for a in J}; Z={len(k)*4 for k in R_}; G=collections.defaultdict(list)
for a,z in F_.items():
    if z in Z and a not in m:
        k=key(a)
        if k in R_: G[R_[k]].append(a)
P._worker_init(); beam._W.update(P._W); out={}
for r,L in G.items():
    n=0
    for a in L:
        best=None
        for v in beam._lifted(a)[1][:3]:
            lv=[[f.split('+')[0]] if '+' not in f else [f] for f in J[r]]
            x=one((a,(1<<20,('',*v[1:4])),lv))[2]
            if best is None or x[0]<best[0]: best=x
            if best[0]==0: break
        if best and best[0]==0: out[a]=tuple(best[-3:]); n+=1
    print('%08x %d copies, %d solved'%(r,len(L),n),flush=True)
pickle.dump(out,open(sys.argv[1],'wb')); print(len(out))
