import pb3
from pb3 import *
B=F['00ac9ac4'][3]; F.clear()
a='00ac9ac4'; F[a]=[B]
G='struct Lk { M* m; Lk(M* a) : m(a) { fn_00adfe40(m); } ~Lk() { fn_00adfd88(m); } };\n'
body=B
def r(*p):
    y=B
    for x,z in p:
        assert x in y,x
        y=y.replace(x,z)
    F[a].append(y)
r(('fn_00c5eb48(t); if (s) { fn_00adfe40(&t->m);','fn_00c5eb48(t); if (s) { M* m = &t->m; fn_00adfe40(m);'),('fn_00adfd88(&t->m)','fn_00adfd88(m)'))
for i in range(len(F[a])):
    y=F[a][i]
    F[a].append(y.replace('if (s) {','if (s == 0) return; {'))
    F[a].append(re.sub(r'(?s)(fn_00adfe40\((?:&t->m|m)\);)(.*)fn_00adfd88\((&t->m|m)\); \} \}\s*$',lambda k:k[0].replace('fn_00adfe40','Lk lk',1) if 0 else k[0],y))
Y=re.sub(r'(?m)^void f\(T\*',lambda k:G+k[0],B).replace('fn_00adfe40(&t->m);','Lk lk(&t->m);').replace('fn_00adfd88(&t->m);','')
F[a]+=[Y,Y.replace('if (s) {','if (s == 0) return; {')]
A2='struct A_ { u32 n, c; char** a; bool grow() { u32 k = c + 4; char** o = a; char** q = (char**)@A(sg.al, k * 4, 0x10010100); if (q == 0) return false; fn_00bc80a0(q, 0, k * 4); if (o) fn_00bc8580(q, o, n * 4); fn_00bc80a0((char**)((n * 4) + (u32)q), 0, (k - n) * 4); a = q; c = k; if (o) sg.al->v1(o, 0x10010100, 0, 0); return true; } bool add(char* d) { if (n + 1 > c) { if (!grow()) return false; } a[n++] = d; return true; } };\n'
TL='struct T { void* vt; u32 b4[3]; M m; T* nx; u32 z2[5]; A_ A; };\n'
H='static inline void* al(Al* p, u32 n, u32 t) { return p->v0(n, t, 0, 0); }\n'
D='static inline char* dup(const char* s) { char* d = (char*)al(sg.al, fn_00bc8710(s) + 1, 0x10020100); if (d) fn_00ac7a50(d, s, fn_00bc8710(s) + 1); return d; }\n'
hd=M+SGd.replace('virtual void v0();','virtual void* v0(u32, u32, int, int);')+X(a,'void fn_00bc80a0(void*, int, u32)','void fn_00bc8580(void*, const void*, u32)','u32 fn_00bc8710(const char*)','void fn_00ac7a50(char*, const char*, u32)')+H+D+A2.replace('@A','al')+TL+X(a,'bool fn_00c5eb48(T*)',*LK)+G
F[a]+=V(hd+'void f(T* t, const char* s) { fn_00c5eb48(t); @1 }',[''],['if (s == 0) return; Lk lk(&t->m); if (t->A.n + 1 > t->A.c) { if (!t->A.grow()) return; } char* d = dup(s); if (d) t->A.a[t->A.n++] = d;','if (s) { Lk lk(&t->m); if (t->A.n + 1 <= t->A.c || t->A.grow()) { char* d = dup(s); if (d) t->A.a[t->A.n++] = d; } }','if (s) { M* m = &t->m; fn_00adfe40(m); if (t->A.n + 1 > t->A.c && !t->A.grow()) { fn_00adfd88(m); return; } char* d = dup(s); if (d) { t->A.a[t->A.n] = d; t->A.n++; } fn_00adfd88(m); }','if (s) { M* m = &t->m; fn_00adfe40(m); if (t->A.n + 1 > t->A.c && !t->A.grow()) { fn_00adfd88(m); return; } char* d = dup(s); if (d) { char** e = &t->A.a[t->A.n]; t->A.n++; *e = d; } fn_00adfd88(m); }'])
if __name__=='__main__': run(1500)
