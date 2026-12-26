from oe9 import z,FE,M_,E1,S1b0
from of3 import R3
def gen(g):
    rc=g.rc
    y=rc(['X* y = x; ','','X* const y = x; ']); Y=rc(['x','y']) if y else 'x'
    un=rc(['','if (unlikely(x == 0)) return false; '])
    lp=rc(['X** p = h; X* c = *p; while (c != Y) { if (c == 0) return false; p = &c->nx; c = *p; } ','X** p = h; X* c = *p; while (c != Y && c != 0) { p = &c->nx; c = *p; } ','X** p = h; while (*p != Y && *p != 0) p = &(*p)->nx; ','X** p = h; while (*p && *p != Y) p = &(*p)->nx; '])
    e=rc(['if (*p == 0) return false; A return true; ','if (*p != 0) { A return true; } return false; ','if (x == 0) return false; A return true; ','bool k = false; if (*p != 0) { A k = true; } return k; ','bool k = false; if (x != 0) { A k = true; } return k; '])
    A=rc(['*p = x->nx; x->nx = 0; ','X* n = x->nx; *p = n; x->nx = 0; '])
    r='static inline bool rm(X** h, X* x) { %s%s%s%s}\n'%(un,y,lp.replace('Y',Y),e.replace('A ',A))
    r+=rc(['static inline void push(X** h, X* x) { x->nx = *h; *h = x; }\n','static inline void push(X** h, X* x) { X* o = *h; x->nx = o; *h = x; }\n'])
    fm=rc(['f->v1(x, 0x10300003, 0, 0); '])
    r+='struct Lk { M* m; Lk(M* a) : m(a) { fn_00adfe40(m); } ~Lk() { fn_00adfd88(m); } };\n'
    v=rc(['fn_00acf1b0(t)->v1(x, 0x10300003, 0, 0); ','Al* al = fn_00acf1b0(t); al->v1(x, 0x10300003, 0, 0); ','t->fin(x); ','t->fin(x, 0x10300003); '])
    a='fn_00ae268c(x); '+v
    b=rc(['x->w84 = 0; x->t = t; ','x->t = t; x->w84 = 0; '])+rc(['push(&t->fr, x); ','x->nx = t->fr; t->fr = x; ','t->rel(x); '])
    c=rc(['if (unlikely(x->fl & 0x80)) { A} else { B}','if (likely((x->fl & 0x80) == 0)) { B} else { A}','if (unlikely((x->fl & 0x80) != 0)) { A} else { B}','if (unlikely(x->is())) { A} else { B}']).replace('A',a).replace('B',b)
    pre=rc(['fn_00acf114(x->q, 0); t->n--; ','fn_00acf114(x->q, 0); --t->n; ','x->cl(); t->n--; ','fn_00acf114(x->q, 0); t->n = t->n - 1; '])
    k=rc(['bool k = rm(&t->l, x); if (likely(k)) { ','bool k = t->rem(x); if (likely(k)) { ','bool k = rm(&t->l, x); if (likely(k != false)) { ','if (likely(t->rem2(x))) { '])
    L=rc(['fn_00adfe40(&t->m); %s fn_00adfd88(&t->m);','{ Lk l_(&t->m); %s }','M* m = &t->m; fn_00adfe40(m); %s fn_00adfd88(m);','t->lock(); %s t->unlock();'])
    B=L%(k+pre+c+' }')
    if rc([0,0,0,1]): B=B.replace('t->','q->'); B='T* q = t; '+B
    if rc([0,0,0,1]): B='X* w = x; '+B.replace('(x','(w').replace(' x->',' w->').replace(' x)',' w)')
    gd=rc(['if (likely(x != 0)) { %s }','if (unlikely(x == 0)) return; %s','if (!likely(x != 0)) return; %s','if (x == 0) return; %s'])%B
    return z+FE+'struct T; struct X { u32 z[2]; T* t; X* nx; u32 z2[8]; u8 q[32]; u32 fl; u32 w84; bool is() { return (fl & 0x80) != 0; } void cl(); };\n'+M_+E1+'inline void X::cl() { fn_00acf114(q, 0); }\n'+r+S1b0+'struct T { u64 z[2]; M m; u32 z2[128]; X* fr; X* l; int n; bool rem(X* x) { return rm(&l, x); } bool rem2(X* x) { bool k = rm(&l, x); return k; } void rel(X* x) { push(&fr, x); } void lock() { fn_00adfe40(&m); } void unlock() { fn_00adfd88(&m); } void fin(X* x, u32 c = 0x10300003) { fn_00acf1b0(this)->v1(x, c, 0, 0); } };\n'+'void f(T* t, X* x) { %s }'%gd
