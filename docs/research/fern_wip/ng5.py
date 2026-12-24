import sys,os,itertools,re
import ng4,ne6; from ng4 import *
from ne6 import CT
F.clear()
from mam import main
P=[]
W='static inline void w1(Ct* c, u32 a, u32 b) { if (c->cur + 2 > c->end) { if (c->cb(c, 2) != 0) return; } u32* q = c->cur; q[0] = a; q[1] = b; c->cur += 2; }\n'
G='struct Cx; extern Cx* gc __asm__("lbl_015502b0");\nextern "C" { void fn_00bce100(Cx*, u8); void fn_00bce110(Cx*, u32, u32); void fn_00b82594(void*); void fn_00b83ecc(void*); void fn_00b83b18(void*); void fn_00b8313c(void*); }\nstruct P3 { u32 z[5]; Ct* c; u32 h[20]; u32 h2[4]; }; struct Q1 { u64 z[3]; u64 q; };\n'
TT='struct T { char z[40]; u32 w40; char z2[53-44]; bool b53; char z3[92-54]; P3* a; P3* b; P3* c; Q1* d; u32 z108; u64 q112; %s };\n'
b='t->b53 = 1; fn_00bce100(gc, ARG); fn_00b82594(t->c->h); fn_00b83ecc(t->b->h); fn_00b83b18(t->a->h); fn_00b8313c(t->a->h2); t->d->q = 0; t->q112 = 0; '
for arg in ('(t->w40 & 1) << 1','(t->w40 & 1) ? 2 : 0','(t->w40 & 1) * 2','(t->w40 << 1) & 2'):
 for ws in ('w1(t->a->c, 0x41db0, 0xffff); w1(t->a->c, 0x41dac, 1); w1(t->a->c, 0x41d7c, 0xffff0001);',):
  for q in ('u8','u32'):
   P.append(SA+CT+W+G.replace('fn_00bce100(Cx*, u8)','fn_00bce100(Cx*, %s)'%q)+TT%''+'void f(T* t) { %s %s fn_00bce110(gc, 0, 1); }'%(b.replace('ARG',arg),ws))
   P.append(P[-1].replace('t->d->q = 0; t->q112 = 0;','t->q112 = 0; t->d->q = 0;'))
C('00b79ce4','P1T',*P); C('00b79f5c','P1T',*P)
P=[]
X2=X.replace('u32 fn_01056994(u32)','void* fn_01056994(u32)').replace('fn_00bce070(u32)','fn_00bce070(void*)').replace('fn_00bce050(u32,','fn_00bce050(void*,')
for ob in ('struct Ob : Vb { void* w4; u32 w8, w12; void* w16; u64 id; inline Ob() : w8(0), w12(0), id(0) {} virtual void v0(); };','struct Bb : Vb { void* w4; u32 w8, w12; inline Bb() : w8(0), w12(0) {} virtual void v0(); }; struct Ob : Bb { void* w16; u64 id; inline Ob() : id(0) {} virtual void v0(); };','struct Ob : Vb { u32 w4; u32 w8, w12; u32 w16; u64 id; inline Ob() : w8(0), w12(0), id(0) {} virtual void v0(); };'):
 for asg in itertools.permutations(('o->w8 = a;','o->w12 = b;','o->w4 = p;','o->w16 = p;')):
   b='void* p = fn_01056994(n); fn_00bc8580(p, s, n); fn_00bce070(p); u32 a, b; fn_00bce050(p, &a, &b); Ob* o = new Ob; %s o->id = c->m.nx(); *out = o; return 0;'%(' '.join(asg))
   if 'u32 w4' in ob: b=b.replace('= p;','= (u32)p;').replace('void* p =','u32 q = (u32)fn_01056994(n); void* p = (void*)q; //').replace('//','').replace(' fn_01056994(n); fn_00bc','fn_00bc',1) if 0 else b.replace('= p;','= (u32)p;')
   P.append(SA+X2+MM+'struct Vb { virtual void v0(); };\n'+ob+'\nint f(C* c, Ob** out, const void* s, u32 n) { %s }'%b)
C('00b7ae68','P1CPP2ObPKvj',*P)
if __name__=='__main__': main()
