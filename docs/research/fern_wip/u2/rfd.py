import sys; G7=sys.argv[1:]; sys.argv=['x','1']
import itertools; from ini3 import *; from swd import ERR
a,f,fn=G7[0],G7[1],G7[2]; T=bat.target(a); s0=open(f).read()
R_=['    void free() { if (p) { p->rel(); p = 0; } }','    void rel() { if (release() == 0) delete this; }','    void addref() { ref_inc(&n); ref_get(&n); }','    int release() { ref_dec(&n); return ref_get(&n); }','struct RefArr { void* p; ~RefArr() { if (p) { fn_00bc3750(p); p = 0; } } };','    ~RefBlock() {}','struct RefBase { ~RefBase() {} };','struct RefItem { int k; RefArr a; };']
assert all(r in s0 for r in R_)
def dep(l,name,n):  # n pass-through layers
    return l.replace(name+'()',name+'_0()',1)+''.join('\n    void %s_%d() { %s_%d(); }'%(name,i+1,name,i) for i in range(n))+'\n    void %s() { %s_%d(); }'%(name,name,n) if n>=0 else l
O=[[dep(R_[0],'free',n) for n in (-1,0,1,2,3)]+['    void free() { if (p != 0) { RefBlock<N>* q = p; q->rel(); p = 0; } }','    void free() { if (!p) return; p->rel(); p = 0; }'],
 [dep(R_[1],'rel',n) for n in (-1,0,1,2,3)]+['    void rel() { if (release() == 0) kill(this); }\n    static void kill(RefBlock* b) { delete b; }','    void rel() { release(); if (ref_get(&n) == 0) delete this; }','    void rel() { if (release() == 0) kill(); }\n    void kill() { delete this; }'],
 [dep(R_[2],'addref',n) for n in (-1,1)],[R_[3],'    int release() { return r_(); }\n    int r_() { ref_dec(&n); return ref_get(&n); }'],
 [R_[4],'struct RefArr { void* p; void clr() { if (p) { fn_00bc3750(p); p = 0; } } ~RefArr() { clr(); } };','struct RefArr { void* p; void clr() { if (p) { fn_00bc3750(p); p = 0; } } void clr1() { clr(); } ~RefArr() { clr1(); } };'],
 [R_[5],'','    ~RefBlock() { }\n    void z_() {}'],[R_[6],'struct RefBase { };','struct RefBase { void c_() {} ~RefBase() { c_(); } };'],[R_[7],'struct RefItem { int k; RefArr a; ~RefItem() {} };','struct RefItem { int k; void* p; ~RefItem() { if (p) { fn_00bc3750(p); p = 0; } } };']]
J=list(itertools.product(*[range(len(o)) for o in O])); random.Random(5).shuffle(J); J=[(0,)*8]+J[:int(os.environ.get('N7','700'))]
def mk(k):
    s=s0
    for r,o,i in zip(R_,O,k): s=s.replace(r,o[i],1)
    return s
def g(z):
    n,k=z; r=compf(fn,n,mk(k),['-O2']); return (9999,k,ERR[-1][-150:]) if isinstance(r,str) else (bat.sc(T,r[1]),k)
with ThreadPoolExecutor(4) as ex: R=sorted(ex.map(g,enumerate(J)))
print(a,R[:4]); open(S+'/rfd_%s_%03d.cpp'%(a,R[0][0]),'w').write(mk(R[0][1]))
