from rd8 import *
import itertools
TW='__asm__ volatile ("tw 31,1,1");'
def try2(A,V,w=700):
    best=None
    for fl,pre in ((['-O2'],'u2'),(['-O3'],'o3'),(['-O2','-fno-exceptions'],'x2')):
        r,D=bat.score(A,V,fl=fl); m=min(r)
        if best is None or m<best[0]: best=(m,fl,pre,r,D)
    m,fl,pre,r,D=best; i=r.index(m); print(A,fl,sorted(r)[:8],i)
    if m==999: g3(A,V)
    elif m: bat.show(A,D[i],w); open(S+'/keep/qz_%s.cpp'%A,'w').write(V[i])
    else: open(S+'/gm/%s_%s.cpp'%(pre,A),'w').write(V[i])
if __name__=='__main__':
    V=[]
    for al in ('u32 r = c & 15; if (r) { u32 q = c + (16 - r); if (e < q) TW else c = q; }','u32 p = c; u32 r = p & 15; if (r) { r = 16 - r; if (e < p + r) TW else c = p + r; }','u32 r = c & 15; if (r) { u32 q = c + (16 - r); if (e >= q) c = q; else TW }','if (c & 15) { u32 q = c + 16 - (c & 15); if (q > e) TW else c = q; }'):
     for b in ('n = (n + 15) & ~15; u32 p = c; if (e < p + n) { TW return 0; } c = p + n; return (void*)p;','u32 p = c; u32 q = p + ((n + 15) & ~15); if (q > e) { TW return 0; } c = q; return (void*)p;','u32 p = c; u32 q = ((n + 15) & ~15) + p; if (e >= q) { c = q; return (void*)p; } TW return 0;','void* p = (void*)c; u32 q = (u32)p + ((n + 15) & ~15); if (q > e) { TW p = 0; } else c = q; return p;'):
      V.append(('#include "wkc2.h"\nstruct Al { u32 z, c, e; void as() { AL } void* al(u32 n) { BB } };\nvoid* f(Al* a, u32 n) { a->as(); return a->al(n); }\n// as ._Z1fP2Alj 00b2f1e4\n').replace('AL',al).replace('BB',b).replace('TW',TW))
      V.append(('#include "wkc2.h"\nstruct Al { u32 z, c, e; };\nvoid* f(Al* a, u32 n) { AL BB }\n// as ._Z1fP2Alj 00b2f1e4\n').replace('AL',al.replace('u32 p = c; u32 r = p','u32 p0 = c; u32 r = p0').replace('p + r','p0 + r')).replace('BB',b).replace('TW',TW).replace('Al {','@@').replace('(c ','(a->c ').replace('= c;','= a->c;').replace('= c ','= a->c ').replace('(void*)c','(void*)a->c').replace(' c = ',' a->c = ').replace('(e ','(a->e ').replace('> e)','> a->e)').replace('- (c','- (a->c').replace('@@','Al {'))
    try2('00b2f1e4',V)
    V=[]
    for lk in ('void lock()','int lock()'):
     for g in ('extern char g_01550498_[];','struct Gm { char z[1864]; u64 m[3]; }; extern Gm g_01550498_;'):
      m='g_01550498_ + 1864' if 'char g' in g else 'g_01550498_.m'
      for b in ('fn_0105af08(M, 0); if (!fn_00b31d50(s->m_44)) { fn_00bcdc80("global SharedBuffer object!!! "); TW } fn_00b3227c(s); fn_0105af28(M);','{ Lg l(M); if (!fn_00b31d50(s->m_44)) { fn_00bcdc80("global SharedBuffer object!!! "); TW } fn_00b3227c(s); }','void* m = (void*)(M); fn_0105af08(m, 0); if (!fn_00b31d50(s->m_44)) { fn_00bcdc80("global SharedBuffer object!!! "); TW } fn_00b3227c(s); fn_0105af28(m);'):
       V.append(('#include "wkc2.h"\nextern "C" { int fn_0105af08(void*, u64); int fn_0105af28(void*); int fn_00b31d50(void*); void fn_00b3227c(void*); int fn_00bcdc80(const char*); }\nstruct Lg { void* m; Lg(void* p) : m(p) { fn_0105af08(m, 0); } ~Lg() { fn_0105af28(m); } };\n'+g+'\nstruct Sb { u32 z[11]; void* m_44; };\nvoid f(Sb* s) { '+b+' }\n// as ._Z1fP2Sb 00b2f3c0\n').replace('(M',"("+m).replace('TW',TW))
    try2('00b2f3c0',V)
    V=[]
    SC='static inline int sc2(u64 a, u64 b, int k) { register u64 p1 __asm__("3") = a; register u64 p2 __asm__("4") = b; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }\n'
    for ct in ('u16','int'):
     for g in ('extern void* g_01550c28_;','extern u32 g_01550c28_;'):
      for lc in ('int r = sc2(CTa, CTb, 169); if (r) fn_00bcc1d0("sys_spu_initialize(%d, %d) failed : %d\\n", a, b, r); g_01550c28_ = (GT)fn_00bcdf30(128, 4096); r = fn_01059448((void*)g_01550c28_, x, y, z, 0); if (r) fn_00bcc1d0("cellSpursInitialize() failed : %d\\n", r);','int r = sc2(CTa, CTb, 169); if (r != 0) { fn_00bcc1d0("sys_spu_initialize(%d, %d) failed : %d\\n", a, b, r); } void* p = fn_00bcdf30(128, 4096); g_01550c28_ = (GT)p; int e = fn_01059448(p, x, y, z, 0); if (e != 0) { fn_00bcc1d0("cellSpursInitialize() failed : %d\\n", e); }'):
       for pt in ('u16 a, u16 b','int a, int b','u32 a, u32 b'):
        for sf in ('int sc2','u32 sc2'):
         V.append('#include "wkc2.h"\nextern "C" { int fn_00bcc1d0(const char*, ...); void* fn_00bcdf30(u32, u32); int fn_01059448(void*, void*, int, int, u64); }\n'+SC+g+'\nvoid f(%s, void* x, int y, int z) { '%pt+lc.replace('CT','(%s)'%ct).replace('GT','void*' if 'void* g' in g else 'u32')+' }\n// as ._Z1f%sPvii 00b31258\n'%{'u':'tt' if '16' in pt else 'jj','i':'ii'}[pt[0]])
    try2('00b31258',V)
