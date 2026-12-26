import pg4
from pg4 import *
F.clear()
a='00ac8128'
h='extern "C" { bool fn_00c5eb48(void*); u32 fn_00bc8710(const char*); }\nstruct Al { virtual void* v0(u32, u32, int, int); };\nstruct SG { u32 z[2]; Al* al; u16 mx; }; extern SG sg __asm__("lbl_0141c5d8");\nextern "C" char lbl_01365ff0[];\nstruct M { u64 z[5]; }; struct B4 { u32 z[3]; }; struct E { char* p; u32 a, b, c; };\nstruct In { u64 z[6]; };\nstruct T { @V vt; union { B4 b4; struct { u32 q4; u32 magic; }; }; M m; u32 a56, a60, a64, a68; u64 a72; u32 n, c; E* a; u32 a92, a96; In in; };\n'+X(a,'void fn_00ab6c68(void*)','void fn_00adf308(M*, const char*)','void fn_00ac7a50(char*, const char*, u32)')
dup=['static inline char* dup(const char* s) { char* r = (char*)sg.al->v0(fn_00bc8710(s) + 1, 0x10020100, 0, 0); return r; }\n']
ini=['t->a68 = 0; t->n = 1; t->c = 4; t->a56 = 0; t->a60 = 0; t->a64 = 0; t->a72 = 0; t->a = 0; t->a92 = 0; t->a96 = 0;','t->a56 = 0; t->a60 = 0; t->a64 = 0; t->a68 = 0; t->a72 = 0; t->n = 1; t->c = 4; t->a = 0; t->a92 = 0; t->a96 = 0;']
al=['E* e = (E*)sg.al->v0(16, 0x10010102, 0, 0); if (e) { e->p = 0; e->a = 0; e->b = 0; e->c = 0; } t->a = e;','E* e = (E*)sg.al->v0(16, 0x10010102, 0, 0); t->a = e; if (e) { e->c = 0; e->p = 0; e->a = 0; e->b = 0; }','t->a = (E*)sg.al->v0(16, 0x10010102, 0, 0); if (t->a) __builtin_memset(t->a, 0, 16);']
du=['if (s) { t->a->p = dup(s); if (t->a->p) fn_00ac7a50(t->a->p, s, fn_00bc8710(s) + 1); }','if (s) { char* q = dup(s); t->a->p = q; if (q) fn_00ac7a50(t->a->p, s, fn_00bc8710(s) + 1); }','if (s) { E* d = t->a; char* q = dup(s); d->p = q; if (q) fn_00ac7a50(t->a->p, s, fn_00bc8710(s) + 1); }']
vs=[('u32','(u32)lbl_01365ff0'),('void* volatile','lbl_01365ff0'),('void*','lbl_01365ff0')]
L=[]
for v,w in vs:
  for c in V(h.replace('@V',v)+dup[0]+'void f(T* t, const char* s) { fn_00ab6c68(&t->b4); t->vt = %s; fn_00adf308(&t->m, "media.m_objectLock"); @0 fn_00c5eb48(t); t->magic = 0x6d646961; @3 @1 @2 }'%w,ini,al,du,['__builtin_memset(&t->in, 0, 48);','In* i = &t->in; i->z[5] = 0; i->z[0] = 0; i->z[1] = 0; i->z[2] = 0; i->z[3] = 0; i->z[4] = 0;','In* i = &t->in; i->z[0] = 0; i->z[1] = 0; i->z[2] = 0; i->z[3] = 0; i->z[4] = 0; i->z[5] = 0;']): L.append(c)
add(a,L)
a='00acb620'
h='struct M { u64 z[5]; }; struct RW { u32 z[6]; }; extern "C" { extern char lbl_01366018[]; } struct Al { virtual void v0(); }; struct SG { u32 z[2]; Al* al; }; extern SG sg __asm__("lbl_0141c5d8");\nstruct E { u8 z[488]; };\nstruct B { B* nx; u32 sz, cap; B* pv; };\nstruct A { Al* al; u32 tag; E* v; u8 inl[1952]; E* b; u32 cap; u32 n; };\nstruct R { Al* al; B* hd; u32 tag; u32 cap; u32 used; };\nstruct T { @V vt; u32 z[37]; RW rw; A a; bool f1; u8 z1[255]; R r; B b0; @P u8 inl[@N]; u64 q[3]; bool f2; };\n'
h=h.replace('@P','').replace('@N','16')
print(calls('00acb620'))
X8=X(a,'void fn_00ac8550(void*, const char*, @8)','void fn_00ae022c(RW*, const char*)','void fn_00ae2454(void*, Al*, u32, int)')
if __name__=='__main__': run(3000)
