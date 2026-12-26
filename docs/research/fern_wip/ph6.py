from pg4 import *
import itertools as it, random
F.clear()
def gen(a,bi,ai,ri,V_,W,late):
    return 'struct M { u64 z[5]; }; struct RW { u32 z[6]; }; extern "C" { extern char lbl_01366018[]; } struct Al { virtual void v0(); }; struct SG { u32 z[2]; Al* al; }; extern SG sg __asm__("lbl_0141c5d8");\nstruct E { u8 z[532]; };\nstruct B { u32 c, u; void* p; B* nx; B* pv; void ini(void* d, u32 n) { '+' '.join(bi)+' } };\nstruct A { Al* al; u32 tag; E* v; u8 inl[2128]; E* b; u32 cap; u32 n; A(Al* a, u32 t) : al(a), tag(t) { '+' '.join(ai)+' } };\nstruct R { Al* al; B* hd; u32 tag; u32 cap; u32 used; B b0; u8 inl[16]; R(Al* a, u32 t) : al(a), tag(t) { '+' '.join(ri)+' } };\nstruct T; '+X(a,'void fn_00ac8550(void*, const char*, void*)','void fn_00ae022c(RW*, const char*)','void fn_00ae2454(void*, Al*, u32, int)')+'struct Q { u64 z[3]; Q(Al* a, u32 t) { fn_00ae2454(this, a, t, 0); } };\nstruct Bs { '+V_+' vt; u32 z[37]; Bs(void* o) { fn_00ac8550(this, "overlay", o); } };\nstruct Bt : Bs { Bt(void* o) : Bs(o) { '+W+' } };\nstruct RL : RW { RL(const char* s) { fn_00ae022c(this, s); } };\nstruct T : Bt { RL rw; A a; bool f1; u8 z1[255]; R r; Q q; bool f2; T(void* o); };\nT::T(void* o) : Bt(o), rw("overlay_rwlock"), a(sg.al, 0x100f0102), '+('' if late else 'f1(0), ')+'r(sg.al, 0x100f0002), q(sg.al, 0x101c0000)'+(' { f1 = 0; f2 = 0; }' if late else ', f2(0) { }')+'\n// as ._ZN1TC1EPv 0'
random.seed(3)
BI=['c = n;','u = 0;','p = d;','nx = 0;','pv = 0;']; AI=['v = (E*)inl;','b = v;','cap = 4;','n = 0;']; RI=['hd = &b0;','cap = 4;','used = 0;','b0.ini(inl, 4);']
def p(x): x=x[:]; random.shuffle(x); return x
for a in ('00acb620','00acb738'):
  L=[gen(a,BI,AI,RI,'u32','vt = (u32)lbl_01366018;',l) for l in (0,1)]
  for _ in range(300):
    ai=p(AI)
    if ai.index('b = v;')<ai.index('v = (E*)inl;'): ai=[{'b = v;':'b = (E*)inl;','v = (E*)inl;':'v = b;'}.get(x,x) for x in ai]
    L.append(gen(a,p(BI),ai,p(RI),'u32','vt = (u32)lbl_01366018;',random.random()<.5))
  add(a,L)
if __name__=='__main__': run(1500)
