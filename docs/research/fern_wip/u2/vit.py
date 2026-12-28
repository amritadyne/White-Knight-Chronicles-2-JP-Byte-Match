import sys;sys.argv=['x','1','1']
from vax import *
T=bat.target('00c393c0'); z=dict((k,0) for k in AX); base=pb(z)
B='struct It { T* p; It(T* q) : p(q) {} };'; assert B in base
IC=['struct Ic { T* p; Ic() {} Ic(T* q) { p = q; } Ic& operator+=(int n) { p += n; return *this; } Ic& operator-=(int n) { return *this += -n; } int operator-(const Ic& r) const { return p - r.p; } };',
 'struct Ic { T* p; Ic() : p(0) {} Ic(T* q) : p(q) {} Ic& operator+=(int n) { p += n; return *this; } Ic operator+(int n) const { Ic t = *this; return t += n; } int operator-(const Ic& r) const { return p - r.p; } };',
 'struct Ib {}; struct Ic : Ib { T* p; Ic() { p = 0; } Ic(T* q) { p = q; } Ic& operator+=(int n) { p += n; return *this; } int operator-(const Ic& r) const { return p - r.p; } };']
ID=['struct It : Ic { It() {} It(T* q) : Ic(q) {} It& operator+=(int n) { (*(Ic*)this) += n; return *this; } It operator+(int n) const { It t = *this; return t += n; } int operator-(const Ic& r) const { return (*(Ic*)this) - r; } };',
 'struct It : Ic { It() {} It(T* q) : Ic(q) {} It& operator+=(int n) { this->p += n; return *this; } It operator+(int n) const { It t = *this; t += n; return t; } int operator-(const Ic& r) const { return this->p - r.p; } };']
INS=['It insert(It w, const T& v) { u32 o = size() == 0 ? 0 : w - begin(); insert_n(w, 1, v); return begin() + o; }',
 'It insert(It w, const T& v) { u32 o = w - begin(); insert_n(w, 1, v); return begin() + o; }',
 'It insert(It w, const T& v) { u32 o = size() == 0 ? 0 : w - begin(); insert_n(w, 1, v); It r = begin(); r += o; return r; }',
 'It insert(It w, const T& v) { It b = begin(); u32 o = size() == 0 ? 0 : w - b; insert_n(w, 1, v); b = begin() + o; return b; }']
CB='struct Cr { ~Cr() {} }; '
V={}
for i,a in enumerate(IC):
  for j,b in enumerate(ID):
    for k,c in enumerate(INS):
      for m in (0,1,2):
        s=base.replace(B,a+'\n  '+b).replace('  It end()','  GV_AI It begin() { return It(f); }\n  GV_AI '+c+'\n  It end()',1)
        s=s.replace('else insert_n(end(), 1, v);',['else insert(end(), v);','else { It r = insert(end(), v); }','else (void)insert(end(), v).p;'][m])
        V[i,j,k,m]=s
def f(t):
    i,(n,s)=t; r=compf('fn_00c393c0',i,s,['-O2']); return (bat.sc(T,r[1]),len(r[1]),n,s) if r!='x' else (9999,0,n,s)
R=ThreadPool(4).map(f,list(enumerate(V.items()))); R.sort(key=lambda x:x[0]); print([x[:3] for x in R[:6]],[x[:3] for x in R[-4:]]); print(ERR[:1]); open(S+'/pb2.cpp','w').write(R[0][3])
d={}
for v,n,k,s in R: d.setdefault((v,n),[]).append(k)
print({a:(len(b),b[0]) for a,b in d.items()})
for v,n,k,s in R:
    if v>26: open(S+'/pb3.cpp','w').write(s); r=compf('fn_00c393c0',9,s,['-O2']); print(k); bat.show('00c393c0',r[1],3000); break
