import mv3; from mv3 import *
F.clear()
from mam import main
for vb,cls in (('virtual','v'),('hand','h')):
 for b in ('if (n > 0) fn_00bcdc40(p); else if (n < 0) { if (p) fn_01056974(p); }','if (n > 0) fn_00bcdc40(p); else if (n < 0 && p) fn_01056974(p);','if (n > 0) fn_00bcdc40(p); else if (n != 0 && p) fn_01056974(p);','if (n != 0) { if (n > 0) fn_00bcdc40(p); else if (p) fn_01056974(p); }'):
  for r in ('',' throw()'):
   H0='extern "C" { void fn_00bcdc40(void*)%s; void fn_01056974(void*)%s; void fn_00bc8190(void*); }\n'%(r,r)
   if cls=='h':
    X=H0+V0+'struct Ba { void* v; int x; ~Ba() { VP(this, v0); } };\nstruct De : Ba { void* p; int y[2]; int n; ~De() { VP(this, v1); %s } };\n'%b
    C('00c648d8','P2De',X+'void f(De* p) { p->~De(); }')
    C('00c64960','P2De',X+'void f(De* p) { p->~De(); fn_00bc8190(p); }')
   else:
    X=H0+'struct Ba { int x; virtual ~Ba() {} };\nstruct De : Ba { void* p; int y[2]; int n; %s virtual ~De(); };\nDe::~De() { '+b+' }'
    F.setdefault('00c648d8',[]).append(('v',W0+X%''+'\n// as ._ZN2DeD1Ev 00c648d8\n'))
    F.setdefault('00c64960',[]).append(('v',W0+X%DL+'\n// as ._ZN2DeD0Ev 00c64960\n'))
P=[]
for w in ('u32* q = p; q[1] = b; q[0] = a; p = q + 2;','u32* q = p; p = q + 2; q[1] = b; q[0] = a;','u32* q = p; q[0] = a; q[1] = b; p = q + 2;'):
 for l in ('for (int i = 0; i < 8; i++) d[i] = s[i];','for (u32 i = 0; i < 8; i++) *d++ = *s++;','for (u32 i = 0; i < 8; i++) { u8 k = s[i]; d[i] = k; }'):
  for v in ('s64 v; cp(&v, h);','union { s64 v; u8 b[8]; } z; cp(z.b, h); s64 v = z.v;','struct { s64 v; } z; cp(&z, h);'):
   vv='z.v' if 'struct {' in v else 'v'
   for b in ('if (t->v == VV) return; t->v = VV; c->w(0x4031c, h[0]); c->w(0x4037c, h[1]);','if (VV != t->v) { t->v = VV; u32 a = h[0]; u32 b = h[1]; c->w(0x4031c, a); c->w(0x4037c, b); }','if (t->v != VV) { t->v = VV; u32* q = c->p; u32 a = h[0]; u32 b = h[1]; c->p = q + 4; q[1] = a; q[0] = 0x4031c; q[3] = b; q[2] = 0x4037c; }'):
     P.append('typedef long long s64;\nstruct Cb { int x[2]; u32* p; inline void w(u32 a, u32 b) { %s } }; struct T { char x[64]; s64 v; };\nstatic inline void cp(void* d_, const void* s_) { u8* d = (u8*)d_; const u8* s = (const u8*)s_; %s }\nvoid f(T* t, Cb* c, const u32* h) { %s %s }'%(w,l,v,b.replace('VV',vv)))
C('00b45d0c','P1TP2CbPKj',*P)
if __name__=='__main__': main()
