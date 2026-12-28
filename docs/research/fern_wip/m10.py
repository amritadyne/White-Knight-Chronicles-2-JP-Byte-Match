from k3 import *
print('-----')
S=os.environ['S'] if 'os' in globals() else __import__('os').environ['S']
CM='// Array of counted references (pointer to an object with a count at 4).\n'
def Q(a,fs,**k):
    r=G(a,fs,**k)
    if r[0]==0: open(S+'/q3/sg_%s.cpp'%a,'w').write(CM+r[3])
VI='inline int vinc(%s p) { return ++*p; }\ninline int vdec(%s p) { return --*p; }\n'
R=[]
for vt in ('volatile int*','volatile u32*','volatile long*'):
  t=vt.split()[1][:-1]
  if t=='long': continue
  R.append(VI%(vt,vt)+'struct Obj { virtual void first(); virtual void destroy(); %s n; void inc() { vinc(&n); } void dec() { if (vdec(&n) == 0) destroy(); } };\n'%t)
  R.append(VI%(vt,vt)+'struct Obj { virtual void first(); virtual void destroy(); volatile %s n; int inc() { return vinc(&n); } int dec() { int r = vdec(&n); if (r == 0) destroy(); return r; } };\n'%t)
  R.append('struct Ct { volatile int n; int operator++() { return ++n; } int operator--() { return --n; } };\nstruct Obj { virtual void first(); virtual void destroy(); Ct n; void inc() { ++n; } void dec() { if (--n == 0) destroy(); } };\n')
RF=['struct Ref { Obj* p; Ref(const Ref& o) : p(o.p) { if (p) p->inc(); } ~Ref() { if (p) p->dec(); p = 0; } void clear() { if (p) p->dec(); p = 0; } };\n','struct Ref { Obj* p; Ref(const Ref& o) { p = o.p; if (p) p->inc(); } ~Ref() { clear(); } void clear() { if (p) { p->dec(); } p = 0; } };\n','struct Ref { Obj* p; Ref(const Ref& o) { Obj* q = o.p; p = q; if (q) q->inc(); } ~Ref() { clear(); } void clear() { if (p) { p->dec(); p = 0; } } };\n']
PRE='inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }\n'
B=['if (cap > n) { new (&at(n)) Ref(r); n++; return; } grow(n + 4); if (cap > n) { new (&at(n)) Ref(r); n++; }','if (n < cap) { new (d + n) Ref(r); n++; } else { fn_00c187a4(this, n + 4); if (n < cap) { new (d + n) Ref(r); n++; } }','if (n < cap) { new (d + n) Ref(r); n++; return; } fn_00c187a4(this, n + 4); if (n < cap) { new (d + n) Ref(r); n++; }','if (n >= cap) { fn_00c187a4(this, n + 4); if (n >= cap) return; } new (d + n) Ref(r); n++;','if (cap <= n) { grow(n + 4); add(r); } else { new (d + n) Ref(r); n++; }']
fs=[]
for a,b,c,q in itertools.product(R,RF,B,('const Ref&','Ref&')):
    fs.append(PRE+a+b+'struct Arr;\nextern "C" void fn_00c187a4(Arr*, u32);\nstruct Arr { u32 cap, n; Ref* d; Ref& at(u32 i) { return d[i]; } void grow(u32 k) { fn_00c187a4(this, k); } void add(%s r) { if (n < cap) { new (d + n) Ref(r); n++; } } void push(%s r) { %s } };\nextern "C" void @(Arr* t, %s r) { t->push(r); }\n'%(q,q,c,q))
Q('00c18864',fs,D=30)
fs=[]
for a,b,l,z,k in itertools.product(R,RF,('for (u32 i = 0; i < n; i++) d[i].clear();','for (u32 i = 0; i < n; i++) { Ref& x = d[i]; x.clear(); }','for (u32 i = 0; i < n; ++i) d[i].~Ref();'),('if (!k) { FR; cap = 0; d = 0; } n = 0;','if (!k) { FR; d = 0; cap = 0; } n = 0;','if (k) n = 0; else { FR; cap = 0; d = 0; n = 0; }'),('u8 k','u32 k','bool k')):
    fs.append(PRE+a+b+'struct Arr;\nextern "C" void fn_000f3500(int, void*, u32);\nstruct Arr { u32 cap, n; Ref* d; void clear(%s) { if (d) { %s %s } } };\nextern "C" void @(Arr* t, u8 k) { t->clear(k); }\n'%(k,l,z.replace('FR','fn_000f3500(1, d, cap * 4)')))
Q('00c18b50',fs,D=60)
