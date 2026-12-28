import os; S=os.environ['S']; from kp import *
s=open(S+'/t86.cpp').read(); L='Lc_00bb8614::Lc_00bb8614(const char'; i=s.index(L); T='re_00bb8614("bad locale name")'; assert T in s
X=['for (int i = 0; i < 2; ++i) ;','for (int i = 0; i < 1; ++i) ;','if ((u32)this == (u32)-1) return;','if (__builtin_constant_p(*(int*)this)) return;','int e = 0; for (int i = 0; i < 1; ++i) e += i; if (e) return;','int n = 3; while (n) --n;','if (this == 0) return;','for (const char* q = "ab"; *q; ++q) ;']
D=['struct St : Ss { St(const char* q) : Ss(q) {} ~St() { @ } };\n','struct Hl { ~Hl() { @ } }; struct Sq { Hl h; Ss s; Sq(const char* q) : s(q) {} operator const Ss&() const { return s; } };\ntypedef Sq St;\n','struct Hl { ~Hl() { @ } }; struct Sq : Hl, Ss { Sq(const char* q) : Ss(q) {} };\ntypedef Sq St;\n','struct Hl { ~Hl() { @ } }; struct Sq : Ss { Sq(const char* q, const Hl& = Hl()) : Ss(q) {} };\ntypedef Sq St;\n']
J=[]
for a,x in enumerate(X):
 for b,d in enumerate(D):
  J.append((s[:i]+d.replace('@',x)+s[i:].replace(T,'re_00bb8614(St("bad locale name"))'),(a,b)))
R=run('00bb8614','_ZN11Lc_00bb8614C1EPKci',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R]); open(S+'/t96.cpp','w').write(J[R[0][2]][0])
