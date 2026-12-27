import os,bat,itertools
S=os.environ['S']; O=[];a='00a6a4e0'
H='struct M { char h[24]; char d[180]; TY n; };\nstruct Vf { u32 z[14]; void (*f)(int, void*, void*, void*, PT, int); };\nextern Vf g_y;\n'
I=['','static inline void ca(int a, M* p, u32 n) { g_y.f(a, p, p, p->d, (PT)n, 0); }\n','static inline void ca(int a, M* p, int n) { g_y.f(a, p, p, p->d, (PT)n, 0); }\n','static inline void ca(int a, M* p, s8 n) { g_y.f(a, p, p, p->d, (PT)n, 0); }\n','static inline void ca(int a, void* p, void* q, void* d, u32 n, int z) { g_y.f(a, p, q, d, (PT)n, z); }\n','static inline void ca(int a, void* p, void* q, void* d, s8 n, int z) { g_y.f(a, p, q, d, (PT)n, z); }\n','static inline s8 ca(M* p) { return p->n; }\n','static inline u32 ca(M* p) { return p->n; }\n']
for ty,pt,i in itertools.product(['s8','char','u8','volatile s8'],['u32','int','void*','s64','u64','char','s8'],I):
    N='p->n' if ty!='u8' else '(s8)p->n'
    c='g_y.f(a, p, p, p->d, (%s)%s, 0);'%(pt,N)
    if 'M* p, ' in i: c='ca(a, p, %s);'%N
    elif 'void* q' in i: c='ca(a, p, p, p->d, %s, 0);'%N
    elif 'ca(M* p)' in i: c='g_y.f(a, p, p, p->d, (%s)ca(p), 0);'%pt
    O.append(((H+i).replace('TY',ty)+'int f(int a, int b, int c, M* p) { %s return 208; }\n// as ._Z1fiiiP1M %s\n'%(c,a)).replace('PT',pt))
r=[]
for i in range(0,len(O),50): x,D=bat.score(a,O[i:i+50]); r+=x
print(sorted(r)[:20]); k=min(range(len(r)),key=lambda i:r[i]); print(O[k][-350:],getattr(bat.comp,'err','')[:200]); x,D=bat.score(a,[O[k]]); bat.show(a,D[0],900) if x[0] else 0
