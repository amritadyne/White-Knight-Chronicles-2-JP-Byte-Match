import pk1
from pk1 import *
D6=list(dict.fromkeys(F['00ad6d08'])); F.clear()
a='00ad336c'; L=[]; random.seed(4)
h3=h.replace(re.search(r'struct V \{.*',H)[0],re.search(r'struct V \{.*',H3)[0])
for i in range(230):
    s=st[:]
    if i: random.shuffle(s)
    if i%2: j=s.index('o->a184 = a;'); s[j:j+1]=['o->a184 = a;','o->a168 = b;'];  s=list(dict.fromkeys(s))
    L.append(h3+'Op* f(T* t, At* at, const char* path, s64 a, s64 b) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; '+P0+' if (unlikely(b < 0)) return fail(t, o, 0x80010707); if (unlikely(a < 0)) return fail(t, o, 0x80010707); if (at) { if (at->fl & 0x3000) return fail(t, o, 0x80010707); if (at->fl & 12) return fail(t, o, 0x80010707); } '+'u32 m = (o->fl & 0x2000) ? 0x201 : 1; if (o->fl & 0x1000) m |= 0x100;'+' void* h = fn_00ad1df4(t, 1, path); if (unlikely(h == 0)) return fail(t, o, 0x8001070a); '+' '.join(s)+' sn(&o->nm, path); '+['o->a148 = m; o->v.set(&nv);','o->v.set(&nv); o->a148 = m;'][i%3>1]+' return fn_00ad2178(t, o); }')
add(a,L)
a='00ad6d08'; L=[]
for x in D6[:2]:
    for c in ('u32 me = (u32)t; cas(&gl, me, 0);','cr((u32)t, 0, &gl);','cr2((u32)t, &gl);','T* me = t; casp(&glp, me, (T*)0);','volatile u32* p = &gl; u32 me = (u32)t; cas(p, me, 0);','cr3(t);','cas2((u32)t);'):
        L.append(x.replace('cas(&gl, (u32)t, 0);',c).replace('void f(T* t)','static inline bool cr(u32 o, u32 n, volatile u32* p) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }\nstatic inline bool cr2(u32 o, volatile u32* p) { return cas(p, o, 0); }\nextern T* volatile glp __asm__("lbl_0153d244");\nstatic inline T* casp(T* volatile* p, T* o, T* n) { return (T*)casr((volatile u32*)p, (u32)o, (u32)n); }\nstatic inline void cr3(T* t) { u32 o = (u32)t; u32 r; do { r = __lwarx(&gl); if (r != o) break; } while (!__stwcx(&gl, 0)); }\nstatic inline void cas2(u32 o) { u32 n = 0; volatile u32* p = &gl; u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); }\nvoid f(T* t)'))
add(a,L)
if __name__=='__main__': run(1300)
