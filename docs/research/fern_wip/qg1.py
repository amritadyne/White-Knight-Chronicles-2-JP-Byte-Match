import re
from pk8 import desc
from pw1 import F,add,run,S,H0
F.clear(); a='00acdf3c'
def st(r,n,ps):
    k=len(ps.split(',')); nm=['a%d'%i for i in range(k)]
    return 'static __attribute__((noinline)) %s %s(%s) { %s__asm__ volatile("" : %s: %s : "memory"); stub_any(); %s}\n'%(r,n,', '.join(p.strip()+' '+q for p,q in zip(ps.split(','),nm)),'' if r=='void' else ('u32' if r=='bool' else r)+' r; ','' if r=='void' else '"=r"(r) ',', '.join('"r"(%s)'%q for q in nm),'' if r=='void' else 'return r; ')
h=H0+'''struct Op; struct T; struct Nx { @VT virtual void v5(Op*); };
struct Nm { const char* s; u32 h; }; struct C1 { u32 z[12]; Nm nm; }; struct C2 { u32 z[2]; u32 b; u32 z1[7]; Nm nm; };
struct X { char s[256]; s64 a, b; };
struct Md { u32 ty; u32 er; const char* s; u32 z; T* a; void* id; void* c; u32 z1; s64 d32; s64 z2; s64 d48; s64 z3; s64 d64; s64 z4; X* x; };
struct T { virtual void v0(); virtual void v1(); virtual void v2(Op*); u32 z[15]; Nx* n; }; struct Op { u32 z[9]; Md* m; u16 fl; };
extern "C" { '''+st('void','fn_00acb11c','T*,Op*,void*,void*,const char*')+st('void','fn_00acbf3c','T*,Op*,void*,void*,const char*')+st('void','fn_00acc2d0','T*,Op*,void*,void*,const char*')+st('void','fn_00accd44','T*,Op*')+st('bool','fn_00acc4f8','T*,Op*,int,const char*,s64*,s64*,void**,void**')+'''void fn_00ab6ca0(void*, u32, int); void fn_00ac7a50(char*, const char*, u32); }
struct Op_tw : Op {}; struct T_tw : T {};
static inline bool own(T* t, Md* m) { return m->ty == 16 && m->a == 0 && m->id == (void*)t; }
static inline bool mine(T* t, Md* m) { return m->a == 0 && m->id == (void*)t; }
static inline void dn(T* t, Op* o) { Md* m = o->m; if (@OW) { m->er = 0; } else { if (likely(t->n != 0)) t->n->v5(o); } }
static inline const char* gn(const Nm& n) { return *n.s ? n.s : 0; }
void f(T* t, Op* o) { if (o->fl & 1) { t->v2(o); return; } @DV Md* m = o->m; @BODY }
'''
A1='if (m->s) { char b[256]; fn_00ac7a50(b, m->s, 256); s64 x = m->d48; s64 y = m->d64; if (fn_00acc4f8(t, o, 1, b, &x, &y, &p, &q)) fn_00acc2d0(t, o, q, p, b); else fn_00acc2d0(t, o, 0, 0, m->s); } else fn_00acc2d0(t, o, 0, 0, 0);'
A2='char b[256]; if (m->s == 0) { fn_00acc2d0(t, o, 0, 0, 0); } else { fn_00ac7a50(b, m->s, 256); s64 x = m->d48; s64 y = m->d64; if (fn_00acc4f8(t, o, 1, b, &x, &y, &p, &q)) fn_00acc2d0(t, o, q, p, b); else fn_00acc2d0(t, o, 0, 0, m->s); }'
SWs='switch (m->ty) { case 8: case 9: case 10: case 11: case 14: case 15: case 17: case 18: case 19: { @AC } break; case 5: fn_00accd44(t, o); break; case 16: if (mine(t, m)) { m->er = 0; } else { X* x = m->x; bool r = fn_00acc4f8(t, o, 1, x->s, &x->a, &x->b, &p, &q); m->er = r ? 0 : 0x80010705; fn_00acc2d0(t, o, q, p, x->s); } break; default: dn(t, o); }'
TL=' if (m->er == 0x80010701) m->er = 0;'
OWN='if (m->d32 == 0) { C1* c = (C1*)m->c; q = m->id; fn_00acb11c(t, o, q, c, gn(c->nm)); } else { C2* c = (C2*)m->c; p = m->id; fn_00acbf3c(t, o, p, &c->b, gn(c->nm)); if (m->ty == 13 && m->er == 0) fn_00ab6ca0(c, 0x100e0100, 3); }'
o1=dict(VT=['virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4();'],
 OW=['unlikely(m->ty == 16) && unlikely(m->a == 0) && m->id == (void*)t','own(t, m)','unlikely(m->ty == 16) && m->a == 0 && m->id == (void*)t','unlikely(own(t, m))','unlikely(m->ty == 16) && !unlikely(m->a != 0) && m->id == (void*)t'],
 DV=['void* p = 0; void* q = 0;','void* q = 0; void* p = 0;'],
 BODY=['if (t != m->a) { '+SWs+TL+' } else { '+OWN+' }','if (t == m->a) { '+OWN+' } else { '+SWs+TL+' }','if (t == m->a) { '+OWN+' return; } '+SWs+TL],
 AC=[A1,A2])
def g(c):
    x=h
    for k in ('BODY','AC','VT','OW','DV'): x=x.replace('@'+k,c[k])
    return x
if __name__=='__main__':
    open('build/try/qq.cpp','w').write('#include "wkc2.h"\n'+g({k:v[0] for k,v in o1.items()})+'\n// as ._Z1fP1TP2Op 00acdf3c\n')
    desc(a,o1,g,80)
