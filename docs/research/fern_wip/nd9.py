import sys,os,itertools
import mab; from mab import *
F.clear()
from mam import main
S_=os.environ['S']
src=open(S_+'/hkok/00b7e3bc.cpp').read(); src=src[:src.index('struct Bo {')]
i=src.index('struct Rs'); src='extern "C" void stub_any();\n'+src[i:]
P=[]
B7='extern "C" { static __attribute__((noinline)) void fn_00b7b244(void* a, void* b) { __asm__("" : : "r"(a), "r"(b)); stub_any(); } void fn_00bcdfb0(void*, u32, u32); }\n'
src2=src.replace('fn_00b89d40(void*, const char*, u32)','fn_00b89d40(void*, u32, u32)').replace('al(const char* s)','al(u32 s)')
for D in ('struct D { u32 z0, z4, w8, w12, w16, z20; u64 q24; };','struct Di { u32 z0, z4, w8, w12, w16, z20; }; struct D : Di { u64 q24; };'):
 for hd in ('Hn h(al(d->w12 + 1024)); *out = new Ob(h);','{ Hn h(al(d->w12 + 1024)); *out = new Ob(h); }','Rs* r = al(d->w12 + 1024); { Hn h(r); *out = new Ob(h); }'):
  for sg in ('const D* d','const D& d'):
   for bo in ('struct Ob { Hn h; char b[16]; char* cur; u64 q; inline Ob(Hn o) : h(o), cur(b), q(0) { fn_00b768c0(this); } };','struct Bo { Hn h; char b[16]; char* cur; inline Bo(Hn o) : h(o), cur(b) { fn_00b768c0(this); } }; struct Ob : Bo { u64 q; inline Ob(const Hn& o) : Bo(o), q(0) {} };'):
    b='%s (*out)->q = d->q24; fn_00bcdfb0((*out)->cur, d->w16, d->w8); fn_00b7b244(c, *out); return 0;'%hd
    if '&' in sg: b=b.replace('d->','d.')
    P.append(src2+B7+D+'\n'+bo+'\nint f(void* c, Ob** out, %s) { %s }'%(sg,b))
    if '&' not in sg:
     for ee in ('const Di* e = d;','const Di& e = *d;','const Di* e = (const Di*)d;'):
      if 'Di' in D and ' : Di' in D: P.append(src2+B7+D+'\n'+bo+'\nint f(void* c, Ob** out, %s) { %s }'%(sg,b.replace('(*out)->q =',ee+' (*out)->q =').replace('d->w8','e%sw8'%('.' if '&' in ee else '->')).replace('d->w16','e%sw16'%('.' if '&' in ee else '->'))))
     P.append(src2+B7+D+'\n'+bo+'\nint f(void* c, Ob** out, %s) { const D* e = d; %s }'%(sg,b.replace('d->w8','e->w8').replace('d->w16','e->w16')))
C('00b7e1f8','PvPP2ObPK1D',*[x for x in P if '& d' not in x]); C('00b7e1f8','PvPP2ObRK1D',*[x for x in P if '& d' in x])
P=[]
SUB='struct Sf { inline Sf() {} virtual void v0(); u8 b4, b5; u32 w8, w12; u16 h16, h18; u8 b20, b21; };\nstruct Six { u32 a, b, c, d, e, f; };\n'
SB2='p8 = new Sf; p8->b4 = o.p8->b4; p8->b5 = o.p8->b5; p8->b20 = o.p8->b20; p8->h18 = o.p8->h18; p8->w8 = o.p8->w8; p8->b21 = o.p8->b21; p8->w12 = o.p8->w12; p8->h16 = o.p8->h16;'
SB3='p8 = new Sf; *p8 = *o.p8;'
for cp in ('p24 = o.p24; if (p24) ++*p24; p28 = o.p28; if (p28) ++*p28;',):
 for m,sx in ((0,'s = o.s;'),(1,'s.a = o.s.a; s.b = o.s.b; s.c = o.s.c; s.d = o.s.d; s.e = o.s.e; s.f = o.s.f;')):
  for bb in ('b20 = o.b20; b21 = o.b21; w12 = o.w12; w16 = o.w16;','w12 = o.w12; w16 = o.w16; b20 = o.b20; b21 = o.b21;'):
   for sb in (SB2,SB3):
    for ini in ('h(), p8(0), w12(0), w16(0), b20(0), b21(0), p24(0), p28(0)','p8(0), w12(0), w16(0), b20(0), b21(0), p24(0), p28(0)'):
     T='struct Tb { Hn h; inline Tb() {} virtual void v0(); };\nstruct T : Tb { Sf* p8; u32 w12, w16; bool b20, b21; int* p24; int* p28; Six s; inline T() : %s {} virtual void v0(); inline void cp(const T& o) { h = o.h; %s %s %s if (o.p8) { %s } } };\n'%(ini.replace('h(), ',''),bb,cp,sx,sb)
     P.append(src+SUB+T+'void f(void* c, T** out, const T* s) { T* t = new T; t->cp(*s); *out = t; }')
C('00b7abd4','PvPP1TPKS0_',*P)
if __name__=='__main__': main()
