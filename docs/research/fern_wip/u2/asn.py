import os,itertools; from swd import *
S=os.environ['S']; s=open(S+'/xsg.h').read()
i=s.index('  Bs& assigni('); j=s.index('  Bs& assign(const E* q, u32 n)')
KS=['u32 k = s.size() - o; if (n < k) k = n;','u32 k = s.m_n - o; if (n < k) k = n;','u32 k = n; if (s.size() - o < k) k = s.size() - o;','if (s.size() - o < n) n = s.size() - o; u32 k = n;','u32 k = s.size() - o; k = n < k ? n : k;','if (s.m_n - o < n) n = s.m_n - o; u32 k = n;']
ER=['erase((u32)(o + k)), erase(0, o);','{ erase(o + k); erase(0, o); }','erase((u32)(o + k), (u32)-1), erase(0, o);']
G=['growi(k)','growi(k, false)']
PS=['const Bs& s, u32 o, u32 n','const Bs& s, u32 o, const u32 n']
W=[('m','Bs& as_(%s) __asm__("fn_00bd78d8");','template <class E> Bs<E>& Bs<E>::as_(const Bs& s, u32 o, u32 n) { %s } template struct Bs<char>;'),
('i','Bs& asi_(%s) { BODY } Bs& as_(%s) __asm__("fn_00bd78d8");','template <class E> Bs<E>& Bs<E>::as_(const Bs& s, u32 o, u32 n) { return asi_(s, o, n); } template struct Bs<char>;'),
('c','static Bs& asi_(Bs* t, %s) { return t->as2_(s, o, n); } Bs& as2_(%s) { BODY } Bs& as_(%s) __asm__("fn_00bd78d8");','template <class E> Bs<E>& Bs<E>::as_(const Bs& s, u32 o, u32 n) { return asi_(this, s, o, n); } template struct Bs<char>;')]
T=bat.target('00bd78d8');R=[]
def f(j):
    k,e,g,w=j
    b='if (s.size() < o) ((Xb*)this)->xran(); %s if (this == &s) %s else if (%s) { T::cpy(my(), s.my() + o, k); eos(k); } return *this;'%(KS[k],ER[e],G[g])
    d=W[w][1].replace('%s',PS[0]).replace('BODY',b); t=W[w][2].replace('%s',b)
    src=s[:i]+'  '+d+'\n'+s[i:].replace('#endif\n','',0)+'\n'+t+'\n'
    r=compf('N2BsIcE3as_E',abs(hash(j))%99999,src,['-O2'])
    return (bat.sc(T,r[1]) if r[1] else 9999,j,len(r[1] or []),src)
from multiprocessing.pool import ThreadPool
R=ThreadPool(3).map(f,list(itertools.product(range(len(KS)),range(3),range(1),range(3))))
R.sort(key=lambda x:x[0]); print([r[:3] for r in R[:8]]); open(S+'/asn.cpp','w').write(R[0][3])
