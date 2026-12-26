import pk4
from pk4 import *
G=dict(F); F.clear()
a='00ad8d6c'
for x in list(dict.fromkeys(G[a])):
    y=x.replace('u32 t; int ty; volatile int er;','int t; int ty; volatile int er;').replace('struct Op { u32 z[13]; const char* s; u32 h;','struct Nm { const char* s; u32 h; const char* g() const { return *s ? s : "N/A"; } };\nstruct Op { u32 z[13]; Nm nm;').replace('u32 q = o->t','int q = o->t')
    for z in ('(*(const char*)*(u32*)&o->nm.s ? (const char*)*(u32*)&o->nm.s : "N/A")','nu(*(u32*)&o->nm.s)','nk(o->nm)','nr(&o->nm)'):
        w=y.replace('*o->s ? o->s : "N/A"',z).replace('const char* p = o->s; if (*p == 0) p = "N/A";','const char* p = %s;'%z)
        add(a,w.replace('\nvoid f(','\nstatic inline const char* nu(u32 s) { return *(const char*)s ? (const char*)s : "N/A"; }\nstatic inline const char* nk(Nm k) { return k.g(); }\nstatic inline const char* nr(const Nm* n) { u32 s = (u32)n->s; if (*(const char*)s == 0) s = (u32)"N/A"; return (const char*)s; }\nvoid f('))
if __name__=='__main__': run(1500)
