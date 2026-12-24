import sys,os,itertools,re
import nb7; from nb7 import *
F.clear()
from mam import main
S_=os.environ['S']
X='extern "C" { u32 fn_01056994(u32); void* fn_00bc8580(void*, const void*, u32); int fn_00bce070(u32); int fn_00bce050(u32, u32*, u32*); int fn_0105af08(void*, u64); int fn_0105af28(void*); }\nvoid* operator new(__SIZE_TYPE__) __asm__("fn_00bc8b30"); void operator delete(void*) __asm__("fn_00bc8190");\n'
MM='struct Mt { u32 x[6]; u64 id; inline void lk() { fn_0105af08(this, 0); } inline void ul() { fn_0105af28(this); } inline u64 nx() { lk(); u64 r = id++; ul(); return r; } };\nstruct C { u32 z[118]; Mt m; };\n'
P=[]
for ob in ('struct Ob { u32 w4, w8, w12, w16; u64 id; inline Ob() : w8(0), w12(0) {} virtual void v0(); };','struct Bb { u32 w4, w8, w12; inline Bb() : w8(0), w12(0) {} virtual void v0(); }; struct Ob : Bb { u32 w16; u64 id; inline Ob() {} virtual void v0(); };','struct Ob { u32 w4, w8, w12, w16; u64 id; inline Ob(u32 p, u32 a, u32 b) : w4(p), w8(a), w12(b), w16(p) {} virtual void v0(); };'):
 ob='struct Vb { virtual void v0(); };\n'+re.sub(r'struct (Ob|Bb) \{','struct \\1 : Vb {',ob)
 for asg in itertools.permutations(('o->w8 = a;','o->w12 = b;','o->w4 = p;','o->w16 = p;')):
  for q in ('u32 p = fn_01056994(n);',):
   nw='new Ob(p, a, b)' if 'Ob(u32' in ob else 'new Ob'
   if 'Ob(u32' in ob and asg!=('o->w8 = a;','o->w12 = b;','o->w4 = p;','o->w16 = p;'): continue
   b='%s fn_00bc8580((void*)p, s, n); fn_00bce070(p); u32 a, b; fn_00bce050(p, &a, &b); Ob* o = %s; %s o->id = c->m.nx(); *out = o; return 0;'%(q,nw,'' if '(' in nw else ' '.join(asg))
   P.append(SA+X+MM+ob+'\nint f(C* c, Ob** out, const void* s, u32 n) { %s }'%b)
C('00b7ae68','P1CPP2ObPKvj',*P)
if __name__=='__main__': main()
