from h69 import *
W='#include "wkc2.h"\n'
T={}
# 0047c728: if (!p->a) return 0; set 0; 
for (i,b),(j,g),r in itertools.product(enumerate(['if (!M->c) return 0; T* t = M->t; M->c->f = 0; if (!t) return 0; if (!fn_0037a3c4(t, 1)) return 0; int v = fn_00041bd0(a); M->c->f = v; return 1;',
 'if (!M->c) return 0; T* t = M->t; M->c->f = 0; if (!t || !fn_0037a3c4(t, 1)) return 0; int v = fn_00041bd0(a); M->c->f = v; return 1;',
 'if (M->c) { T* t = M->t; M->c->f = 0; if (t && fn_0037a3c4(t, 1)) { int v = fn_00041bd0(a); M->c->f = v; return 1; } } return 0;',
 'if (!M->c) return 0; M->c->f = 0; if (!M->ready()) return 0; int v = fn_00041bd0(a); M->c->f = v; return 1;',
 'if (!M->c) return 0; T* t = M->t; M->c->f = 0; if (!ok(t)) return 0; int v = fn_00041bd0(a); M->c->f = v; return 1;',
 'N* m = M; if (!m->c) return 0; T* t = m->t; m->c->f = 0; if (!t) return 0; if (!fn_0037a3c4(t, 1)) return 0; int v = fn_00041bd0(a); M->c->f = v; return 1;',
 'N* m = M; if (!m->c) return 0; m->c->f = 0; if (!m->ready()) return 0; int v = fn_00041bd0(a); M->c->f = v; return 1;', 'if (!M->c) return 0; T* t = M->t; M->c->f = 0; if (t) { if (fn_0037a3c4(t, 1)) { int v = fn_00041bd0(a); M->c->f = v; return 1; } } return 0;',
 'int r; if (!M->c) goto no; { T* t = M->t; M->c->f = 0; if (!t) goto no; if (!fn_0037a3c4(t, 1)) goto no; int v = fn_00041bd0(a); M->c->f = v; r = 1; goto out; } no: r = 0; out: return r;',
 'int r; if (M->c) { T* t = M->t; M->c->f = 0; if (t && fn_0037a3c4(t, 1)) { int v = fn_00041bd0(a); M->c->f = v; r = 1; } else r = 0; } else r = 0; return r;',
 'if (!M->c || !M->begin()) return 0; int v = fn_00041bd0(a); M->c->f = v; return 1;','return M->c && M->begin() && put(a);','return run(M, a);']),enumerate(['extern N* M;','struct G { N* m; }; extern G g;\n#define M g.m','struct G { N* m; }; extern G* g;\n#define M g->m','static inline N* get() { return *(N**)&gg; }\n#define M get()']),('int','bool')):
  T[f'{i}{j}{r[0]}']=W+'struct T; extern "C" { void* fn_0037a3c4(T*, int); int fn_00041bd0(void*); } static inline bool ok(T* t) { return t && fn_0037a3c4(t, 1); }\nstruct C { char p[16]; int f; }; struct N { char p[12]; C* c; u32 x; T* t; inline bool begin() { T* q = t; c->f = 0; if (!q) return false; return fn_0037a3c4(q, 1); } inline bool ready() { if (!t) return false; return fn_0037a3c4(t, 1); } }; extern N* gg; static inline int run(N* m, void* a);\n'+g+' static inline int run(N* m, void* a) { if (!m->c) return 0; T* t = m->t; m->c->f = 0; if (!t) return 0; if (!fn_0037a3c4(t, 1)) return 0; int v = fn_00041bd0(a); M->c->f = v; return 1; } static inline bool put(void* a) { int v = fn_00041bd0(a); M->c->f = v; return true; }'+f'\nextern "C" {r} fn_0047c728(void* a) {{ '+b+' }\n'
sv(0x47c728,T,6)
