# first.py LIST OUT.pkl FORMS [FORMS...]: near.py from the plain lifts; also writes OUT.near for later steps
import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from near import *
L=[int(l[:8],16) for l in open(sys.argv[1])]; lv=[x.split(',') for x in sys.argv[3:]]
P._worker_init(); beam._W.update(P._W); out={}; nr={}
for a in L:
    vs=beam._lifted(a)[1]
    if not vs: continue
    vs=sorted(vs,key=lambda v:v[0]!='unpeeled')
    best=None
    for v in vs[:3]:
        r=one((a,(1<<20,('',*v[1:4])),lv))[2]
        if best is None or r[0]<best[0]: best=r
        if best[0]==0: break
    if best[0]<(1<<20): nr[a]=(best[0],tuple(best[1:]))
    if best[0]==0: out[a]=best
    print('%08x %d [%s]'%(a,best[0],best[1]),flush=True)
    if len(nr)%20==0: pickle.dump(out,open(sys.argv[2],'wb')); pickle.dump(nr,open(sys.argv[2][:-4]+'.near','wb'))
pickle.dump(out,open(sys.argv[2],'wb')); pickle.dump(nr,open(sys.argv[2][:-4]+'.near','wb')); print('match',len(out),'of',len(L))
