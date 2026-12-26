import ph4
from ph4 import *
G4=F['00ac8128']; F.clear()
add('00ac8310',[G4[i] for i in (10,14,26,30,42,46)])
for a in ('00acb620','00acb738'):
  h='struct M { u64 z[5]; }; struct RW { u32 z[6]; }; extern "C" { extern char lbl_01366018[]; } struct Al { virtual void v0(); }; struct SG { u32 z[2]; Al* al; }; extern SG sg __asm__("lbl_0141c5d8");\nstruct E { u8 z[488]; };\n#define INL inline __attribute__((always_inline))\nstruct B { B* nx; u32 sz, cap; B* pv; void ini(u32 c) { @I } };\nstruct A { Al* al; u32 tag; E* v; u8 inl[1952]; E* b; u32 cap; u32 n; A(Al* a, u32 t) : al(a), tag(t) { @A } };\nstruct R { Al* al; B* hd; u32 tag; u32 cap; u32 used; B b0; u8 inl[4]; R(Al* a, u32 t) : al(a), tag(t) { @R } };\nstruct T; '+X(a,'void fn_00ac8550(void*, const char*, void*)','void fn_00ae022c(RW*, const char*)','void fn_00ae2454(void*, Al*, u32, int)')+'struct Q { u64 z[3]; Q(Al* a, u32 t) { fn_00ae2454(this, a, t, 0); } };\nstruct Bs { @V vt; u32 z[37]; Bs(void* o) { fn_00ac8550(this, "overlay", o); } };\nstruct RL : RW { RL(const char* s) { fn_00ae022c(this, s); } };\nstruct T : Bs { RL rw; A a; bool f1; u8 z1[255]; R r; u32 pad[3]; Q q; bool f2; T(void* o); };\nT::T(void* o) : Bs(o), rw("overlay_rwlock"), a(sg.al, 0x100f0102), @O r(sg.al, 0x100f0002), q(sg.al, 0x101c0000)@F { @S }\n// as ._ZN1TC1EPv 0'
  L=[]
  for v in V(h,['x'],['x'],['x']): pass
  import itertools as it
  for V_,W in (('u32','vt = (u32)lbl_01366018;'),('void* volatile','vt = lbl_01366018;')):
    for I in ('nx = 0; sz = 0; cap = c; pv = 0;','cap = c; sz = 0; nx = 0; pv = 0;'):
      for A_ in ('v = (E*)inl; b = v; cap = 4; n = 0;','n = 0; cap = 4; b = (E*)inl; v = b;'):
        for R_ in ('hd = &b0; cap = 4; used = 0; b0.ini(4);','b0.ini(4); hd = &b0; cap = 4; used = 0;'):
          for O_,F_,S_ in (('','',W+' f1 = 0; f2 = 0;'),('f1(0), ',', f2(0)',W)):
            L.append(h.replace('@V',V_).replace('@I',I).replace('@A',A_).replace('@R',R_).replace('@O',O_).replace('@F',F_).replace('@S',S_))
  add(a,L)
if __name__=='__main__': run(2500)
