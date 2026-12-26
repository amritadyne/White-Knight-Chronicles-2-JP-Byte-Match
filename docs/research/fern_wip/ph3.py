import ph2
from ph2 import *
F.clear()
a='00ac8128'
h='extern "C" { bool fn_00c5eb48(void*); u32 fn_00bc8710(const char*); }\nstruct Al { virtual void* v0(u32, u32, int, int); };\nstruct SG { u32 z[2]; Al* al; u16 mx; }; extern SG sg __asm__("lbl_0141c5d8");\nextern "C" char lbl_01365ff0[];\nstruct M { u64 z[5]; }; struct B4 { u32 z[3]; }; struct E { char* p; u32 a, b, c; };\nstruct In { u64 z[6]; };\nstruct T { @V vt; union { B4 b4; struct { u32 q4; u32 magic; }; }; M m; u32 a56, a60, a64, a68; u64 a72; u32 n, c; E* a; u32 a92, a96; In in; };\n'+X(a,'void fn_00ab6c68(void*)','void fn_00adf308(M*, const char*)','void fn_00ac7a50(char*, const char*, u32)')
L=[]
du=['Al* al = sg.al; u32 n = fn_00bc8710(s) + 1; char* q = (char*)al->v0(n, 0x10020100, 0, 0);@x','@y = (char*)al2(sg.al, fn_00bc8710(s) + 1);','u32 n; Al* al = sg.al; n = fn_00bc8710(s); @y = (char*)al->v0(n + 1, 0x10020100, 0, 0);','Al* al = sg.al; u32 n = fn_00bc8710(s) + 1; @y = (char*)al->v0(n, 0x10020100, 0, 0);']
du2=[]
for d in du:
    if '@x' in d: du2+=[d.replace('@x',' t->a->p = q;')+' if (q) @C',d.replace('@x',' E* d = t->a; d->p = q;')+' if (q) @C']
    else: du2+=[d.replace('@y','t->a->p')+' if (t->a->p) @C',d.replace('@y','char* q = t->a->p')+' if (q) @C']
du3=[]
for d in du2:
    for c in ('{ u32 k = fn_00bc8710(s) + 1; fn_00ac7a50(t->a->p, s, k); }','fn_00ac7a50(t->a->p, s, fn_00bc8710(s) + 1);'): du3.append('if (s) { '+d.replace('@C',c)+' }')
for v,w in vs[:2]:
  for c in V(h.replace('@V',v)+'static inline void* al2(Al* al, u32 n) { return al->v0(n, 0x10020100, 0, 0); }\nvoid f(T* t, const char* s) { fn_00ab6c68(&t->b4); t->vt = %s; fn_00adf308(&t->m, "media.m_objectLock"); @0 fn_00c5eb48(t); t->magic = 0x6d646961; @3 @1 @2 }'%w,[ini[1],ini[0],ini[0].replace('t->a68 = 0; ','').replace('t->a64 = 0;','t->a64 = 0; t->a68 = 0;'),ini[0].replace('t->a68 = 0; t->n = 1; t->c = 4;','t->n = 1; t->c = 4; t->a68 = 0;')],[al[0],al[1]],du3,['In* i = &t->in; i->z[5] = 0; i->z[0] = 0; i->z[1] = 0; i->z[2] = 0; i->z[3] = 0; i->z[4] = 0;','In* i = &t->in; i->z[0] = 0; i->z[1] = 0; i->z[2] = 0; i->z[3] = 0; i->z[4] = 0; i->z[5] = 0;']): L.append(c)
add(a,L)
if __name__=='__main__': run(3000)
