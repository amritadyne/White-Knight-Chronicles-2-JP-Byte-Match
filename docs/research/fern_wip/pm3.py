import pm2
from pm2 import *
from pk8 import desc
o4=dict(
 T=['u32 o, r; do { o = ld(p); r = casr(p, o, 0); } while (unlikely(o != r)); return (Op*)o;','u32 o; do { o = ld(p); } while (unlikely((int)o != casi(p, o, 0))); return (Op*)o;','int o; do { o = ld(p); } while (unlikely(casi(p, o, 0) != o)); return (Op*)o;','Op* o; do { o = (Op*)ld(p); } while (unlikely((Op*)casi(p, (u32)o, 0) != o)); return o;','u32 o; do { o = ld(p); } while (unlikely(casi(p, o, 0) != (int)o)); return (Op*)o;','u32 o; do { o = ld(p); } while (unlikely(casr(p, o, 0) != o)); return (Op*)o;','u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, 0))); return (Op*)o;'],
 U=['while (!cas(p, 0, (u32)l))','while (unlikely(!cas(p, 0, (u32)l)))','while (likely(!cas(p, 0, (u32)l)))','while (!likely(cas(p, 0, (u32)l)))','do { if (likely(cas(p, 0, (u32)l))) return; @N @L } while (1);','while (unlikely(casi(p, 0, (u32)l) != 0))','while (casr(p, 0, (u32)l) != 0)','while (casi(p, 0, (u32)l) != 0)'],
 N=['Op* n = tk(p);','Op* n; n = tk(p);','Op* h = tk(p); Op* n = h;'],
 L=TL, V=['likely','unlikely',''],
 E=['while (o) { fn_00c5eb70(o); f(c, o); o = o->nx; }','for (; o != 0; o = o->nx) { fn_00c5eb70(o); f(c, o); }','while (o) { fn_00c5eb70(o); (*f)(c, o); o = o->nx; }'],
 P=['volatile u32* p = &t->fr; Op* l = tk(p);','Op* l = tk(&t->fr);','S& s = *(S*)&t->fr; Op* l = tk(&s.v);'],
 B=['if (likely(l != 0)) pb(p, l);','if (l != 0) pb(p, l);','if (unlikely(l == 0)) ; else pb(p, l);','pc(p, l);'],
 X=['','if (l) '])
def g4(c):
    s=H4.replace('@W','struct S { volatile u32 v; };\n'+pm2.AP.replace('@V','@V'))
    s=s.replace(re.search(r'static inline Op\* tk.*',s)[0],'static inline Op* tk(volatile u32* p) { @T }')
    s=s.replace('struct S {','static inline void pb(volatile u32* p, Op* l);\nstruct S {')+'static inline void pb(volatile u32* p, Op* l) { @U { @N @L } }\nstatic inline void pc(volatile u32* p, Op* l) { if (likely(l != 0)) pb(p, l); }\nstatic inline void ea(Op* o, Fn f, void* c) { @E }\nvoid f(T* t, Fn fn, void* c) { if (unlikely(!fn_00c5f334(t))) return; fn_00adfe40(&t->m56); fn_00adfe40(&t->m120); @P @Xea(l, fn, c); @B ea(t->a, fn, c); ea(t->b, fn, c); ea(t->c, fn, c); ea(t->d, fn, c); fn_00adfd88(&t->m120); fn_00adfd88(&t->m56); }'
    if 'volatile u32* p' not in c['P']: c=dict(c,B=c['B'].replace('(p,','(&t->fr,'))
    for k in 'LTUNEPBXV': s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__': desc(a,o4,g4,95)
