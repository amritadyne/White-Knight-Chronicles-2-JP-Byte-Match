import f8; from f8 import *; import fam
o=dict(F); o7=f8.o; F.clear()
for x in ('00b54d58','00b54ec0','00b54bd0','00b4b27c'):
    F[x]=[]
    for l,s in o7[x]:
        if l[0]!='a': continue
        s=Z(s)
        if x=='00b54bd0': s=s.replace('T* f(int k','T* f(void*, int k').replace('_Z1fiP2Rxii','_Z1fPviP2Rxii')
        u=s.replace('struct L1 : stub_C {','struct M0 : stub_C { virtual ~M0() {} };\nstruct L1 : M0 {')
        w=s.replace('struct L1 : stub_C {','struct M0 : stub_C { virtual ~M0() {} };\nstruct M1 : M0 { virtual ~M1() {} };\nstruct L1 : M1 {')
        F[x]+=[(l+'u',u),(l+'w',w),(l+'x',u.replace('virtual ~L1() {} };','virtual ~L1() {} };\nstruct L0_ : L1 { L0_(int y, int z) : L1(y, z) {} virtual ~L0_() {} };').replace('T : L1','T : L0_').replace(': L1(y, z), ',': L0_(y, z), '))]
D='if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; '
EX={'c':'fn_00bc87a0(q, s); n = m; return q;','d':'n = m; return (char*)cp(q, s);','e':'n = m; fn_00bc87a0(q, s); return q;'}
for x in ('00b24904','00b24d64'):
  F[x]=[]
  bs=[s for l,s in o[x] if l[1:]=='11' and l[0]=='1'][0]
  i=bs.index('struct Al {'); j=bs.index('struct L1')
  for nm,e in EX.items():
    for k,b in enumerate((
     'struct Al { u32 n; Al() : n(0) {} char* dup(const char* s) { '+D+e+' } };\nstruct Bf { Al a; char* p; Bf(const char* s) { p = a.dup(s); } '+DT%('a.n','a.n'),
     'struct Al { u32 n; Al() : n(0) {} char* dup(const char* s) { '+D+e+' } };\nstruct Bf : Al { char* p; Bf(const char* s) : p(dup(s)) {} '+DT%('n','n'),
     'struct Al { u32 n; Al() : n(0) {} };\nstatic inline char* dup(const char* s, u32& n) { '+D+e+' }\nstruct Bf : Al { char* p; Bf(const char* s) { p = dup(s, n); } '+DT%('n','n'),
     'struct Al { u32 n; Al() : n(0) {} };\nstatic inline char* dup(const char* s, u32& n) { '+D+e+' }\nstruct Bf : Al { char* p; Bf(const char* s) : p(dup(s, n)) {} '+DT%('n','n'),
     'struct Al { u32 n; Al(u32 m) : n(m) {} };\nstatic inline char* dup(const char* s, u32& n) { '+D+e+' }\nstruct Bf { Al a; char* p; Bf(const char* s) : a(0), p(0) { p = dup(s, a.n); } '+DT%('a.n','a.n'))):
      if nm=='d': b='static inline char* cp(char* q, const char* s) { fn_00bc87a0(q, s); return q; }\n'+b
      for r,(ty,ca) in enumerate((('const char* s','s'),('const char* const& s','s'))):
        for t in (0,1):
          s=bs[:i]+b+bs[j:]
          if r: s=s.replace('L1(const char* s)','L1(const char* const& s)')
          if t: s=s.replace('struct L1 : stub_C','struct Mx : stub_C { virtual ~Mx() {} };\nstruct L1 : Mx')
          F[x].append((nm+str(k)+str(r)+str(t),s))
if __name__=='__main__': main()
