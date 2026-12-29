import sys,re
exec(open('/tmp/claude-0/h2426.py').read().split("if k=='0':")[0])
def R(t,*p):
  for a,b in p:
    if a not in t: print('MISSING',a[:50])
    t=t.replace(a,b)
  return t
if k=='0':
  t=R(UK('00321304'),('u32 f0 : 10; u32 on : 1; u32 f1 : 21;','u32 w;'),('char b[16]','char b[528]'),('e->on = 1;','e->w |= 2097152;'),('e->on = 0;','e->w &= ~2097152;'))
  t=R(t,('void*, u64 a, int n) { if (!a) return; if (!n) return; E* e = (E*)a;','void*, E* e, int n) { if (!e) return; if (!n) return;')); i=t.index('for (int i'); W('00321304',t[:i]+'@@1 } }',alts=[('@@1',['for (int i = 0; i != n; i++, e++) { if (e->a) { fn_0003f364(b, e->a, &g_00321304_0); if (!fn_0003dda0(b, 0)) { e->w |= 2097152; continue; } } e->w &= ~2097152; }','for (int i = 0; i != n; i++, e++) { bool r = false; if (e->a) { fn_0003f364(b, e->a, &g_00321304_0); r = !fn_0003dda0(b, 0); } if (r) e->w |= 2097152; else e->w &= ~2097152; }','for (int i = 0; i != n; i++, e++) { if (e->a) { fn_0003f364(b, e->a, &g_00321304_0); if (fn_0003dda0(b, 0) == 0) { e->w |= 2097152; } else e->w &= ~2097152; } else e->w &= ~2097152; }'])],flags='-O2',mx=9)
if k=='1':
  t=UK('00983318'); i=t.index('extern "C" {\nint'); 
  for a,m,fl in (('00983318',536870912,0),('009833c8',0,1)):
    t=UK(a); print(t[-900:]) if a[-2:]=='c8' else None
    if m:
      t=t.replace('u32 x:2; u32 f:1; u32 y:29;','u32 w;'); i=t.index('extern "C" {\nint')
      W(a,t[:i]+'extern "C" int fn_@A(void* s, u32* k, int c) { D** e = stub_00980458(s, *k); @@1 }',alts=[('@@1',['int r = 0; if (e) { D* d = *e; if (d) { if (c) d->w &= ~M; else d->w |= M; r = 1; } } return r;','int r = 0; if (e && *e) { D* d = *e; if (c) d->w &= ~M; else d->w |= M; r = 1; } return r;','int r; if (e && *e) { D* d = *e; r = 1; if (c) d->w &= ~M; else d->w |= M; } else r = 0; return r;','if (!e || !*e) return 0; D* d = *e; if (c) d->w &= ~M; else d->w |= M; return 1;'])],flags='-O2',mx=9) if 0 else W(a,(t[:i]+'extern "C" int fn_@A(void* s, u32* k, int c) { D** e = stub_00980458(s, *k); @@1 }'),alts=[('@@1',[x.replace('M','%du'%m) for x in ['int r = 0; if (e) { D* d = *e; if (d) { if (c) d->w &= ~M; else d->w |= M; r = 1; } } return r;','int r = 0; if (e && *e) { D* d = *e; if (c) d->w &= ~M; else d->w |= M; r = 1; } return r;','int r; if (e && *e) { D* d = *e; r = 1; if (c) d->w &= ~M; else d->w |= M; } else r = 0; return r;','if (!e || !*e) return 0; D* d = *e; if (c) d->w &= ~M; else d->w |= M; return 1;']])],flags='-O2',mx=9)
if k=='2':
  t=R(UK('00212ef8'),('u32 e[8];','u32 zz; u32 e[8];'),('u32 z : 4; u32 f : 4; u32 y : 24;','u32 w;'),(',const))','))'),('((O*)o)->f = 0;','((O*)o)->w &= ~251658240;'),('u32 fn_@A','@@r fn_@A'),('return stub_00212c04(p, o);','@@c'),('(void* p0, O2_0* p1)','(void* p0, u32 p1)'))
  W('00212ef8',t,alts=[('@@r',['void','u32']),('@@c',['stub_00212c04(p, a);'])],flags='-O2',mx=9)
if k=='3':
  t=R(UK('006751c0'),('u32 a:2; bool f:1; bool ok() const { return f; } u32 b:29;','u32 a:2; u32 f:1; u32 b:29; @@t ok() const { return f; }')); i=t.index('int fn_@A')
  t=t[:i]+'''int fn_@A(S* s, void*, W* w) { @@1 void* h = w->h; if (fn_0004fff4(w, h, s->k)) s->x208 = 0; else fn_0004517c(w, h, s->k, &s->x208, &s->x218, &s->x220, 1.0f); if (!s->ok()) return 3; if (!fn_005eba10(s->o)) return 3; s->f = 0; fn_00044168(@@2, h, 1320, 1.0f); return 3; } }'''
  W('006751c0',t,alts=[('@@t',['int','u8','bool']),('@@1',['','u32 o = (u32)w;','W* o = w;']),('@@2',['w','(W*)o','o'])],flags='-O2',mx=99)
if k=='4':
  t=R(UK('00212ef8'),('u32 e[8];','u32 zz; u32 e[8];'),('u32 z : 4; u32 f : 4; u32 y : 24;','u32 w;'),(',const))','))'),('((O*)o)->f = 0;','((O*)o)->w &= ~251658240;'),('u32 fn_@A','@@r fn_@A'),('O2_0* o_b = o; if (q) o_b->k','if (q) o->k')) if 'u32 z : 4' in UK('00212ef8') else None
  if t is None:
    t=UK('00212ef8'); t=t.replace('(void* p0, u32 p1) { u32 r','(void* p0, @@p p1) { u32 r').replace('(p, a); }','(p, o); }').replace('void fn_@A','@@r fn_@A').replace('stub_00212c04(p, o)','@@c')
  W('00212ef8',t,alts=[('@@p',['O2*','O2_0*','u32']),('@@r',['void','u32','int']),('@@c',['stub_00212c04(p, o)','return stub_00212c04(p, o)','stub_00212c04(p, (u32)o)'])],flags='-O2',mx=99)
if k=='5':
  t=UK('0098325c'); 
  for a,M,off in (('00983318',536870912,1332),('009833c8',2,1344)):
    b='#include "wkc2.h"\nstruct D { char p[%d]; u32 w; void on() { w |= M; } void off() { w &= ~M; } void st(bool b) { if (b) on(); else off(); } }; struct TT { D* o; };\nextern "C" static TT* __attribute__((noinline)) stub_00980458(void* p0, u32 p1) { TT* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }\n'%off
    b=b+'static inline @@r go(void* s, u32 k, int c) { @@1 }\nextern "C" @@q fn_@A(void* s, u32* k, int c) { @@2 }'
    b=b.replace('M',str(M))
    W(a,b,alts=[('@@2',['return go(s, *k, c);']),('@@r',['int','bool']),('@@q',['int','bool']),('@@1',['TT* t = stub_00980458(s, k); if (t && t->o) { if (c) t->o->off(); else t->o->on(); return 1; } return 0;','TT* t = stub_00980458(s, k); if (!t || !t->o) return 0; if (c) { t->o->off(); return 1; } t->o->on(); return 1;','TT* t = stub_00980458(s, k); if (t) { D* d = t->o; if (d) { int r = 1; if (c) d->off(); else d->on(); return r; } } return 0;','TT* t = stub_00980458(s, k); if (t) { D* d = t->o; if (d) { if (c) { d->off(); return 1; } else { d->on(); return 1; } } } return 0;','TT* t = stub_00980458(s, k); if (!t || !t->o) return 0; t->o->st(!c); return 1;'])],flags='-O2',mx=99)
