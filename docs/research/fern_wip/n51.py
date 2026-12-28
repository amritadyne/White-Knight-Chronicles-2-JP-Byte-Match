import os,re,itertools,swd,bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; s=open('docs/research/hk_leads/w_00df8a40.cpp').read(); T=bat.target('00df8a40')
fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
H=s[:s.index('static inline void update')]
BD='hkpWorld* w = X->world; if (w) { if (w->lock) { hkpWorldOperation op; op.type = 22; op.entity = Y; fn_00e05dc8(w, op); return; } w->lockIt(); hkpEntity* e[1]; e[0] = Y; w->sim->reintegrate(e, 1, w, 7); if (X->shape) fn_00e23cf8(e, 1, w); if (!fn_00df2b80(X)) { if (w->b210 && R->motion.type != 5) fn_00df2d68(X); fn_00e381d0(w, R); } Q* q = w->q88; if (q) q->flag = 1; w->unlock(); }'
UN='union Hd { hkpEntity* p; u32 i; };\nstruct Hs { union { hkpEntity* p; u32 i; }; };\nstruct Hq { hkpEntity* p; Hq(hkpEntity* q) : p(q) { } hkpEntity* operator->() const { return p; } };\n'
DL={'u32':('u32 h = (u32)r;','((hkpEntity*)h)','(hkpEntity*)h'),'int':('int h = (int)r;','((hkpEntity*)h)','(hkpEntity*)h'),'union':('Hd h; h.p = r;','h.p','h.p'),'unioni':('Hd h; h.i = (u32)r;','h.p','h.p'),'sunion':('Hs h; h.p = r;','h.p','h.p'),'wrap':('Hq h(r);','h','h.p'),'ptr':('hkpEntity* h = r;','h','h'),'ptrint':('hkpEntity* h = (hkpEntity*)(u32)r;','h','h'),'u64':('unsigned long long h = (u32)r;','((hkpEntity*)(u32)h)','(hkpEntity*)(u32)h'),'arr':('hkpEntity* h[1]; h[0] = r;','h[0]','h[0]')}
SG=['hkpEntity* r','hkpRigidBody* r','hkpEntity& r_','hkpEntity* const r']
J=[]
for k,sg,o,pr in itertools.product(DL,range(4),range(4),range(3)):
    d,x,y=DL[k]
    b=BD.replace('X->',x+'->').replace('fn_00df2b80(X)','fn_00df2b80(%s)'%y).replace('fn_00df2d68(X)','fn_00df2d68(%s)'%y).replace('= Y;','= %s;'%y)
    if o==0: b=b.replace('R->','r->').replace('w, R)','w, r)')
    if o==1: b=b.replace('R->','t0->').replace('w, R)','w, t0)'); d='hkpEntity* t0 = r; '+d
    if o==2: b=b.replace('R->motion','r->getMotion()->').replace('->getMotion()->.','->getMotion()->').replace('w, R)','w, r)')
    if o==3: b=b.replace('R->',x+'->').replace('w, R)','w, '+y+')')
    if pr==0: f='static inline void update(%s) { %s%s }\n'%(SG[sg],'hkpEntity* r = &r_; ' if sg==2 else '',d+' '+b)+'extern "C" void fn_00df8a40(hkpRigidBody* a, float f) { a->getMotion()->ag(f); update(%sa); }\n'%('*' if sg==2 else '')
    if pr==1: f='extern "C" void fn_00df8a40(%s, float f) { %s%s r->getMotion()->ag(f); %s }\n'%(SG[sg],'hkpEntity* r = &r_; ' if sg==2 else '',d,b)
    if pr==2: f='extern "C" void fn_00df8a40(%s, float f) { %sr->getMotion()->ag(f); %s %s }\n'%(SG[sg],'hkpEntity* r = &r_; ' if sg==2 else '',d,b)
    J.append((H+UN+f,(k,sg,o,pr)))
def g(t):
    k,(x,n)=t
    try: q=swd.compf('fn_00df8a40',k,x,fl)
    except TypeError: q='x'
    return (bat.sc(T,q[1]) if q!='x' else 9999,n,k)
R=sorted(ThreadPool(3).map(g,list(enumerate(J))))
print(R[:8]); print(swd.ERR[:1])
for c in range(4): print(c,[(k_,[x[0] for x in R if x[1][c]==k_][0]) for k_ in sorted(set(x[1][c] for x in R))])
open(S+'/df8.cpp','w').write(J[R[0][2]][0])
