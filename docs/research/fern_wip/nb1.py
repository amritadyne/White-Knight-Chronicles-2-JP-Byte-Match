import sys
import na9; from na9 import *
import itertools as it
F.clear()
from mam import main
HH='''struct Rs { u32 z[3]; int rc; };
extern "C" { void fn_00b89af8(void*); void* fn_00c61740(void*, const char*); void* fn_00c6b7a8(void*); Rs* fn_00b7bf50(const char*, u32); Rs* fn_00b89d40(void*, const char*, u32); }
void* operator new(__SIZE_TYPE__) __asm__("fn_00bc8b30"); void operator delete(void*) __asm__("fn_00bc8190");
extern char co[] __asm__("lbl_01552ac0"); struct Mg { char z[80]; char m[4]; }; Mg mg __asm__("lbl_01551208");
struct Hn { Rs* p; inline Hn() : p(0) {} inline Hn(Rs* r) : p(r) { if (p) p->rc++; } inline Hn(const Hn& o) : p(o.p) { if (p) p->rc++; } inline ~Hn() { fn_00b89af8(this); } inline Hn& operator=(const Hn& o) { if (this != &o) { fn_00b89af8(this); p = o.p; if (p) p->rc++; } return *this; } };
#define LOG fn_00c6b7a8(fn_00c61740(co, "[mx] (error) host memory allocation failure"))
'''
P=[];Q=[]
for ob in ('struct Bo { Hn h; inline Bo() {} virtual void v0(); }; struct Ob : Bo { TT inline Ob() {} virtual void v0(); };',):
 for sel in ('Rs* r; if (m == 1) { r = fn_00b89d40(mg.m, s, 128); if (!r) LOG; } else r = fn_00b7bf50(s, 128);','Rs* r; if (m != 1) r = fn_00b7bf50(s, 128); else { r = fn_00b89d40(mg.m, s, 128); if (!r) LOG; }','Rs* r = m == 1 ? al(s) : fn_00b7bf50(s, 128);'):
  for bd in ('{ Hn h(r); o->h = h; }','o->h = Hn(r);','o->h = r;','Hn h(r); o->h = h;'):
   for ti in ('',' = 0'):
    s=SA+HH.replace('#define','#define',1)+'static inline Rs* al(const char* s);\n'+ob.replace('TT','')+'\nstatic inline Rs* al(const char* s) { Rs* r = fn_00b89d40(mg.m, s, 128); if (!r) LOG; return r; }\nint f(void* c, Ob** out, const char* s, int m) { Ob* o = new Ob; %s %s *out = o; return 0; }'%(sel,bd)
    if ti: continue
    P.append(s)
    Q.append(s.replace('{  inline Ob()','{ bool b; inline Ob()').replace('const char* s, int m) { Ob*','const char* s, bool b, int m) { Ob*').replace('*out = o;','o->b = b; *out = o;'))
    Q.append(s.replace('{  inline Ob()','{ bool b; inline Ob()').replace('const char* s, int m) { Ob*','const char* s, bool b, int m) { Ob*').replace('*out = o;','*out = o; o->b = b;'))
for ty in ("u8","u32","int"):
  Q+=[q.replace("bool b, int m","%s b, int m"%ty) for q in Q[:8]]+[q.replace("bool b;","u8 b;").replace("bool b, int m","%s b, int m"%ty) for q in Q[:8]]
_P=P; _Q=Q
C('00b7e554','PvPP2ObPKci',*P); C('00b7e84c','PvPP2ObPKcbi',*Q)
for a,sz,fn in (('00b7e6b4',400,'fn_00b84374'),('00b7e3bc',1316,'fn_00b84464')):
 P=[]
 for bc in ('h(o), cur(b) { fn_00b768c0(this); }','h(o) { cur = b; fn_00b768c0(this); }'):
  for r in ('Hn h(al(s));','Rs* r = fn_00b89d40(mg.m, s, 128); if (!r) LOG; Hn h(r);'):
   for pp in ('Hn','const Hn&'):
    for q in ('*out = new Ob(h);','Ob* o = new Ob(h); *out = o;'):
     for md in ('struct Md { char z[%d]; inline Md(void* o) { %s(this, o); } };'%(sz-24,fn),):
      P.append(SA+HH+'extern "C" { void fn_00b768c0(void*); void %s(void*, void*); }\n'%fn+'static inline Rs* al(const char* s) { Rs* r = fn_00b89d40(mg.m, s, 128); if (!r) LOG; return r; }\nstruct Bo { Hn h; char b[16]; char* cur; inline Bo(%s o) : %s };\n%s\nstruct Ob : Bo { Md m; inline Ob(%s o) : Bo(o), m(this) {} };\nint f(void* c, Ob** out, const char* s) { %s %s return 0; }'%(pp,bc,md,'const Hn&',r,q))
 C(a,'PvPP2ObPKc',*P)
if __name__=='__main__': main()
