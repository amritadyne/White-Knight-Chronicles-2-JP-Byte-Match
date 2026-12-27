src=open(__import__('os').environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
s=open(S+'/best/00b0be08.cpp').read(); V=[]
for ta in ('int','s8','u32','u8','s16'):
 for x in ('t->a = a; t->b = k; t->c = n;','t->a = a; t->c = n; t->b = k;','t->b = k; t->a = a; t->c = n;','t->b = k; t->c = n; t->a = a;','t->c = n; t->a = a; t->b = k;'):
  for tk in ('long long','int','u32'):
   mk={'long long':'x','int':'i','u32':'j'}[tk]; ma={'int':'i','s8':'a','u32':'j','u8':'h','s16':'s'}[ta]
   V.append(s.replace('s8 q412 = t->a; q412 = a; t->b = k; t->c = n;',x).replace('s8 a, const void* s, int n, long long k','%s a, const void* s, int n, %s k'%(ta,tk)).replace('fP1TiPKvix','fP1T%sPKvi%s'%(ma,mk)))
go('00b0be08',V)
s=open(S+'/best/00b2e4dc.cpp').read(); V=[]
i=s.index('void* f(u32 n')
for lk in ('Mx* m = &g.m;','Mx& m = g.m;','void* m = &g.m;','int* m = g.m.m;'):
 for ll in ('A','B','C'):
  L={'A':('fn_0105af08(m, 0);','fn_0105af28(m);'),'B':('lk(m);','ul(m);'),'C':('Lk l(m);','')}[ll]
  for bd in ('g.b++; u32 k = g.c + n; u32 dd = g.d; g.c = k; if (dd < k) g.d = k;','g.b++; g.c += n; if (g.d < g.c) g.d = g.c;','g.b++; g.c = g.c + n; if (g.c > g.d) g.d = g.c;'):
   H='static inline void lk(Mx* m) { fn_0105af08(m, 0); }\nstatic inline void ul(Mx* m) { fn_0105af28(m); }\nstruct Lk { Mx* m; Lk(Mx* p) : m(p) { fn_0105af08(m, 0); } ~Lk() { fn_0105af28(m); } };\n'
   if 'Mx&' in lk: L=tuple(x.replace('m, 0','&m, 0').replace('28(m)','28(&m)').replace('lk(m)','lk(&m)').replace('ul(m)','ul(&m)').replace('l(m)','l(&m)') if 'lk' in x or 'ul' in x or '01' in x or 'Lk' in x else x for x in L)
   if lk[0]!='M' and ll!='A': continue
   b='CK(g.ok); { %s %s %s %s }'%(lk,L[0],bd,L[1])
   for rr in ('return g.cb ? g.cb(n, a) : fn_00bcdf30(a, n);','if (g.cb) return g.cb(n, a); return fn_00bcdf30(a, n);'):
    V.append(s[:i]+H+'void* f(u32 n, u32 a) { %s %s }\n// as ._Z1fjj 00b2e4dc\n'%(b,rr))
go('00b2e4dc',V)
s=open(S+'/best/00b2ee00.cpp').read(); V=[]
i=s.index('struct E {'); j=s.index('void f(')
for h,e in (('struct E { int x[8]; int u; int y[6]; }; struct G { int z; E e[32]; E* at(u8 i) { return &e[i]; } }; extern G g __asm__("lbl_G");\n','g.at(i)'),
 ('struct E { int x[8]; int u; int y[6]; }; struct G { int z; E e[32]; E* at(u32 i) { return e + i; } }; extern G g __asm__("lbl_G");\n','g.at(i)'),
 ('struct E { int x[8]; int u; int y[6]; }; struct G { int z; E e[32]; }; extern G g __asm__("lbl_G"); static inline E* at(u32 b, u32 i) { return (E*)(b + i * 60); }\n','at((u32)g.e, i)'),
 ('struct E { int x[8]; int u; int y[6]; }; struct G { int z; E e[32]; }; extern G g __asm__("lbl_G"); static inline E* at(void* b, u32 o) { return (E*)((char*)b + o); }\n','at(g.e, i * 60)'),
 ('struct E { int x[8]; int u; int y[6]; }; struct Ar { E e[32]; E& operator[](u8 i) { return e[i]; } }; struct G { int z; Ar e; }; extern G g __asm__("lbl_G");\n','&g.e[i]'),
 ('struct E { int x[8]; int u; int y[6]; }; struct Ar { E e[32]; E* at(int i) { return e + i; } }; struct G { int z; Ar e; }; extern G g __asm__("lbl_G");\n','g.e.at(i)'),
 ('struct E { int x[8]; int u; int y[6]; }; struct G { int z; E e[32]; }; extern G g __asm__("lbl_G");\n','&g.e[i]'),
 ('struct E { int x[8]; int u; int y[6]; }; struct G { int z; E e[32]; }; G g __asm__("lbl_G") = {1};\n','&g.e[i]')):
 for pre in ('E* e = X;','E& r = *X; E* e = &r;','u32 q = (u32)X; E* e = (E*)q;'):
  for tl in (s[s.index('CK(0 == e->u)'):],s[s.index('CK(0 == e->u)'):].replace('CK(0 == e->u)','CK(e->u == 0)')):
   for ck in ('CK(i <= 31); ','CK(i < 32); '):
    V.append(s[:i]+h+'void f(u32 a, u8 i, u32 m, u32 n) { '+ck+pre.replace('X',e)+' '+tl)
print(s[j:])
go('00b2ee00',V)
