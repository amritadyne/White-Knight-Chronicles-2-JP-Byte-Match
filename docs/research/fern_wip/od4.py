import od3; from od3 import *
F.clear()
h=A3[0]
PC=['static inline X* pcas(P p, X* o, X* n) { X* r; do { r = (X*)__lwarx(CP); if (r != o) break; } while (!__stwcx(CP, (u32)n)); return r; }\n','static inline X* pcas(P p, X* o, X* n) { do { X* r = (X*)__lwarx(CP); if (r != o) return r; } while (!__stwcx(CP, (u32)n)); return o; }\n','static inline X* pcas(P p, X* o, X* n) { return (X*)casr((volatile u32*)p, (u32)o, (u32)n); }\n','static inline X* pcas(P p, X* o, X* n) { u32 r; do { r = __lwarx(CP); if (r != (u32)o) break; } while (!__stwcx(CP, (u32)n)); return (X*)r; }\n','static inline X* pcas(P p, X* o, X* n) { X* r; do { r = (X*)__lwarx(CP); if (r != o) return r; } while (!__stwcx(CP, (u32)n)); return r; }\n','static inline u32 pcas(P p, u32 o, u32 n) { do { u32 r = __lwarx(CP); if (r != o) return r; } while (!__stwcx(CP, n)); return o; }\n','static inline u32 pcas(P p, u32 o, u32 n) { u32 r; do { r = __lwarx(CP); if (r != o) return r; } while (!__stwcx(CP, n)); r = o; return r; }\n']
PU=['static inline void push(P h, X* x) { X* o; do { o = LDP; x->nx = o; } while (unlikely(CS != o)); }\n','static inline void push(P h, X* x) { X* o; X* r; do { o = LDP; x->nx = o; r = CS; } while (unlikely(r != o)); }\n','static inline void push(P h, X* x) { X* o; do { o = LDP; x->nx = o; } while (unlikely(CS != x->nx)); }\n','static inline void push(P h, X* x) { do { x->nx = LDP; } while (unlikely(CSN != x->nx)); }\n','static inline void push(P h, X* x) { X* r; do { x->nx = LDP; r = CSN; } while (unlikely(r != x->nx)); }\n']
for pt in ('volatile u32*','X* volatile*'):
 for pc in PC:
  for pu in PU:
   uu='u32 pcas' in pc
   cs_='pcas(h, o, x)' if not uu else '(X*)pcas(h, (u32)o, (u32)x)'
   ldp='(X*)ld((volatile u32*)h)'
   q=(pc+pu).replace('CSN',cs_.replace('o,','x->nx,').replace('(u32)o','(u32)x->nx')).replace('CS',cs_).replace('LDP',ldp).replace('(P ','(%s '%pt).replace('CP','(volatile u32*)p')
   a='x->mg = %s; '%hex((26217<<16)|28499)+'Al* al = fn_00acf1b0(t); al->v1(x, 0x10400303, 0, 0); '
   C('00ad1628','P1TP1X',z+h+FE+XD+'struct T { u32 z[130]; %s hd; u32 z2[5]; u32 n; };\n'%('X*' if 'X*' in pt else 'u32')+E1+S1b0+q+'void f(T* t, X* x) { fn_00acaa14(x, 2, 0); add(&t->n, -1); if (unlikely(x->fl & 0x800)) { %s} else { fn_00aca3e8(x); x->ow = t; push(&t->hd, x); } }'%a)
r=RMs[0]
for w,pre in enumerate(['if (likely(fn_00c5f334(t))) { bool k = fn_00c5eb70(x); volatile u32* fq = &x->fl; if (likely(k)) { %s } }','if (!likely(fn_00c5f334(t))) return; bool k = fn_00c5eb70(x); volatile u32* fq = &x->fl; if (!likely(k)) return; %s','if (likely(fn_00c5f334(t)) && likely(fn_00c5eb70(x))) { volatile u32* fq = &x->fl; %s }','if (!likely(fn_00c5f334(t))) return; if (!likely(fn_00c5eb70(x))) return; volatile u32* fq = &x->fl; %s','if (likely(fn_00c5f334(t))) { if (likely(fn_00c5eb70(x))) { volatile u32* fq = &x->fl; %s } }']):
  for l in ('orf(fq, 0x300); fn_00adfe40(&t->m); if (rm(&t->l, x)) { fn_00adfd88(&t->m); fn_00ad1628(t, x); return; } fn_00adfd88(&t->m);','orf(fq, 0x300); fn_00adfe40(&t->m); bool r = rm(&t->l, x); fn_00adfd88(&t->m); if (r) fn_00ad1628(t, x);'):
   C('00ad536c','P1TP1X',z+h+FE+'struct T; struct X { X* nx; u32 z[11]; volatile u32 fl; };\n'+M_+r+'struct T { u64 z[15]; M m; u32 z2[95]; X* l; };\n'+S628+'void f(T* t, X* x) { %s }'%(pre%l))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],80); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:6])
