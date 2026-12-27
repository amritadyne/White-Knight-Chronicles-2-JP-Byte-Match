import bat,os,itertools,re
S=os.environ['S']; s=open(S+'/keep/hj_00b45d0c.cpp').read(); print(s[-900:]); V=[]
b=re.search(r'static inline void cv\(.*\n',s)[0]
C=[]
for t1,t2 in itertools.product(('u8','volatile u8','char','s8'),('const u8','const volatile u8','const char','const s8')):
  L=['q[%d] = v[%d];'%(i,i) for i in range(8)]
  for body in (' '.join(L),' '.join('*q = *v; q++; v++;' for i in range(8)),' '.join('*q++ = *v++;' for i in range(8)),'for (int i = 0; i < 8; i++) q[i] = v[i];','for (int i = 0; i < 8; i += 4) { q[i] = v[i]; q[i + 1] = v[i + 1]; q[i + 2] = v[i + 2]; q[i + 3] = v[i + 3]; }'):
   C.append('static inline void cv(void* a, const void* b) { %s* q = (%s*)a; %s* v = (%s*)b; %s }\n'%(t1,t1,t2,t2,body))
for st in ('struct C1 { u8 c; };','struct C1 { u8 c; void s(const C1& o) { c = o.c; } };'):
  C.append(st+'\nstatic inline void cv(void* a, const void* b) { C1* q = (C1*)a; const C1* v = (const C1*)b; '+' '.join('q[%d] = v[%d];'%(i,i) for i in range(8))+' }\n')
  C.append(st+' template <int N> struct Cp { static inline void f(C1* q, const C1* v) { *q = *v; Cp<N - 1>::f(q + 1, v + 1); } }; template <> struct Cp<0> { static inline void f(C1*, const C1*) {} };\nstatic inline void cv(void* a, const void* b) { Cp<8>::f((C1*)a, (const C1*)b); }\n')
C.append('struct C2 { u8 a, b; }; struct C4 { C2 a, b; }; struct C8 { C4 a, b; };\nstatic inline void cv(void* a, const void* b) { *(C8*)a = *(const C8*)b; }\n')
C.append('struct C2 { u8 a, b; }; struct C4 { u8 a, b, c, d; }; struct C8 { C4 a, b; };\nstatic inline void cv(void* a, const void* b) { ((C8*)a)->a = ((const C8*)b)->a; ((C8*)a)->b = ((const C8*)b)->b; }\n')
C.append('struct C8 { u8 a[8]; };\nstatic inline void cv(void* a, const void* b) { *(C8*)a = *(const C8*)b; }\n')
C.append('struct C8 { u8 a[8]; } __attribute__((packed));\nstatic inline void cv(void* a, const void* b) { *(C8*)a = *(const C8*)b; }\n')
C.append('static inline void cv(void* a, const void* b) { __builtin_memcpy(a, b, 8); }\n')
C.append('struct P8 { u64 v; } __attribute__((packed));\nstatic inline void cv(void* a, const void* b) { *(u64*)a = ((const P8*)b)->v; }\n')
for c in C: V.append(s.replace(b,c))
r,D=bat.score('00b45d0c',V,fl=['-O2']); k=r.index(min(r)); print(r); bat.show('00b45d0c',D[k],600)
print(C[k]); open(S+('/keep/hj_%s.cpp' if r[k] else '/gm/u2_%s.cpp')%'00b45d0c','w').write(V[k])
