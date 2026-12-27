import re
from pk8 import desc
from pw1 import F,add,run,S
F.clear(); a='00acc3c0'
s=re.sub(r'\n// as.*','',open(S+'/keep/tw_00acc3c0.cpp').read()); i=s.rindex('int f(T*'); pre=s[:i].replace('struct Q_tw_tw : Q_tw {};','')
h=pre+'''static inline void sm_(Nm* n, const char* s) { u32 k = fn_00aceee0(s); n->h = k; n->s = s; }
struct Sw { Q* q; S* o; Sw(Q* a, S* n) : q(a), o(a->s) { a->s = n; } ~Sw() { q->s = o; } };
int f(T* t, Q* q, void* a, void* b, @PT path, const void* p) { @Q S s = {0}; @N0(&s.nm, 0); @O @T }'''
A='s.v = G.v;';B_='s.ty = 8;';C='@N1(&s.nm, (const char*)path);';D='s.p = p;'
import itertools
O=[]
for o in itertools.permutations([A,B_,C,D]): O.append(' '.join(o))
O=[' '.join([A,B_,C,D])]+[x for x in O if x!=' '.join([A,B_,C,D])]
o1=dict(PT=['const char*','const void*','const u8*'],Q=['','Q_tw* r = (Q_tw*)q;'],N0=['sn','sm_'],N1=['sn','sm_'],O=O,
 T=['S* o = q->s; q->s = &s; fn_00acc2d0(t, q, a, b, (const char*)path); q->s = o; return s.er;','{ Sw w(q, &s); fn_00acc2d0(t, q, a, b, (const char*)path); } return s.er;','S* o = r->s; r->s = &s; fn_00acc2d0(t, q, a, b, (const char*)path); r->s = o; return s.er;','S* o = q->s; q->s = &s; fn_00acc2d0(t, q, a, b, s.nm.s); q->s = o; return s.er;'])
def g(c):
    x=h
    for k in ('O','PT','Q','N0','N1','T'): x=x.replace('@'+k,c[k])
    return x
if __name__=='__main__': desc(a,o1,g,80)
