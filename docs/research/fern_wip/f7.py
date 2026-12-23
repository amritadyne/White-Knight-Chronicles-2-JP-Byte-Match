import f6; from f6 import *; import fam
F.clear()
MP='static inline int mp(u32 k) { switch (k) { %s } return 6; }\n'
O={'a':'case 1: return 1; case 7: return 7; case 5: return 5; case 4: return 4; case 3: return 3; case 2: return 2;',
'b':'case 0: return 6; case 1: return 1; case 7: return 7; case 5: return 5; case 4: return 4; case 3: return 3; case 2: return 2; case 6: return 6;',
'c':'case 1: return 1; case 2: return 2; case 3: return 3; case 4: return 4; case 5: return 5; case 7: return 7;','d':'case 2: return 2; case 3: return 3; case 4: return 4; case 5: return 5; case 7: return 7; case 1: return 1; default: return 6;'}
B='struct L1 : stub_C { int b, a; L1(int y, int z) : b(z), a(y) {} virtual ~L1() {} };\n'
for x in ('00b54d58','00b54ec0','00b54bd0'):
  for o in O:
    M=MP%O[o]
    D1='struct T : L1 { Op p; int t; T(int k, Rx* q, int y, int z)%s; virtual ~T(); };\n'
    D2='struct L2 : L1 { Op p; L2(Rx* q, int y, int z) : L1(y, z), p(q) {} virtual ~L2() {} };\nstruct T : L2 { int t; T(int k, Rx* q, int y, int z)%s; virtual ~T(); };\n'
    for n,(d,i) in enumerate(((D1,'L1(y, z), p(q)'),(D2,'L2(q, y, z)'))):
      for m,b in enumerate((' : '+i+', t(mp(k)) {}',' : '+i+' { t = mp(k); }')):
        if x!='00b54bd0': s=d%''+'T::T(int k, Rx* q, int y, int z)'+b+'\n// as ._ZN1TC1EiP2Rxii '+x+'\n'
        else: s=d%b.replace('}',' }')+'T* f(int k, Rx* q, int y, int z) { return new T(k, q, y, z); }\n// as ._Z1fiP2Rxii '+x+'\n'; s=s.replace('};;','} ;').replace(' };',' };')
        if x=='00b54bd0': s=s.replace('{ };','{}').replace(' }; virtual ~T',' } virtual ~T')
        s=W+PF+M+B+s
        F.setdefault(x,[]).append((o+str(n)+str(m),s)); F[x].append((o+str(n)+str(m)+'r',s.replace('Op(Rx* q) : p(q)','Op(Rx* const& q) : p(q)').replace('L2(Rx* q','L2(Rx* const& q')))
x='00b4b27c'
F[x]=[(o,W+PF+MP%O[o]+'struct L1 : stub_C { int b, a; L1(int y, int z) : b(z), a(y) {} virtual ~L1() {} };\nstruct T : L1 { int t; T(int k, int y, int z) : L1(y, z), t(mp(k)) {} virtual ~T(); };\nT* f(void*, int k, int y, int z) { return new T(k, y, z); }\n// as ._Z1fPviii '+x+'\n') for o in O]
F[x]+=[(l+'n',s.replace('f(void*, ','f(').replace('Pviii','iii')) for l,s in F[x]]
for x,o,vo in (('00aece1c',18,32),('00aed0c8',17,28)):
  H='struct G { %s virtual Rx* mk(const char*, const char*); };\nextern "C" { extern G* gg; extern char s1[], s2[]; }\nstruct T { int z[%d]; Op h; };\n'%(' '.join('virtual void v%d();'%i for i in range(vo//4)),o)
  for k,b in enumerate(('Op& h = t->h; if (!h.p) h = Op(gg->mk(s1, s2)); return h;','Op& h = t->h; if (!h.p) h = gg->mk(s1, s2); return Op(h.p);','Op& h = t->h; if (h.p == 0) { Op n(gg->mk(s1, s2)); h = n; } return Op(h.p);')):
    for r in (0,1):
      s=W+PF+H+'Op f(T* t) { '+b+' }\n// as ._Z1fP1T '+x+'\n'
      F.setdefault(x,[]).append((str(k)+'r'*r,s.replace('Op(const Op& o) : p(o.p) { if (p)','Op(const Op& o) { p = o.p; if (p)') if r else s))
# string ctor with old Bf wrappers
for x in ('00b24904','00b24d64'):
  P=PB+VB['1'].replace('Bf(const char* s) { p = dup(a, s); }','Bf(const char* const& s) { p = dup(a, s); }')
  for k,(a,b,i) in enumerate((('struct L1 : stub_C { Bf n; L1(const char* s) : n(s) {} virtual ~L1() {} };\nstruct T : L1 { bool b; Ar<Op> c; ','','L1(s)'),)):
    for r,c in enumerate(('stub_C(); int zz; ','stub_C(); int zz; stub_C(int); ')):
      for v in '1235':
        for q in (0,1):
          P=PB+(VB[v].replace('const char* s) {','const char* const& s) {',3) if q else VB[v])
          aa=a.replace('L1(const char* s)','L1(const char* const& s)') if q else a
          F.setdefault(x,[]).append((v+str(k)+str(r)+str(q),W+P.replace('stub_C(); ',c,1)+aa+'T(const char* s, bool z); virtual ~T(); };\nT::T(const char* s, bool z) : '+i+', b(z) {}\n// as ._ZN1TC1EPKcb '+x+'\n'))
if __name__=='__main__': main()
