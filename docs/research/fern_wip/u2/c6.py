import os,re,itertools
t=open(os.environ['S']+'/u2/c4.py').read(); exec(t[:t.index("O=[]\nfor b in")])
H=H0.replace("struct By17","struct Rs { u32 z0[6]; int m_24; char s[17]; }; struct By17")
B={'00a6bd20':'Ob* e = 0; Ob* d; u32 t[10]; if (p->m_24 == 0) { int z = fn_00a59fdc(a, t, &d, &e, 1); int r = z; if (z == 0) { r = -11; if (e) { *(char*)e = z; e->m_20 &= 0x7fffffff; goto o; } } p->m_24 = r; } o: CALL return 28;',
'00a6b6dc':'u32 t[10]; Ob* d; Ob* e; int r = fn_00a59fdc(a, t, &d, &e, 0); if (r == 0) { r = -11; if (e) { if (p->m_24 == 0 && e->m_68 != 0) e->m_20 |= 0x80000000; goto o; } } p->m_24 = r; o: CALL return 52;',
'00a6beac':'Ob* e; Ob* d; u32 t[14]; int r; if (p->m_24 == 0) { r = fn_00a59fdc(a, t, &d, &e, 0); if (r != 0) return -1; if (e == 0) return -1; __builtin_memcpy(e, ((Rs*)p)->s, 17); } CALL return 48;'}
for a,b in B.items():
    O=[]
    for x3,k7,k8,fr,inl in itertools.product(['const void*','u32','int*','const int*'],['u32','int','bool'],['const void*','u32'],['void','int','u32'],[0,1,2]):
        h=H.replace('struct Tf { u32 z[14]; void (*f)(void*, const void*, const void*, const void*, u32, const void*); };','struct Tf { u32 z[14]; %s (*f)(void*, const void*, const void*, %s, %s, %s); };'%(fr,x3,k7,k8))
        ar='&p->m_24' if x3!='u32' else '(u32)&p->m_24'
        call='g_y.f(a, p, p, %s, 1, 0);'%ar
        if inl==1: h+='static inline void rp(void* a, Rq* p) { const Tf* g = &g_y; %s }\n'%call.replace('g_y.','g->'); call='rp(a, p);'
        if inl==2: h+='static inline void rp(void* a, const void* p, const void* q, %s r, int k) { g_y.f(a, p, q, r, k, 0); }\n'%x3; call='rp(a, p, p, %s, 1);'%ar
        O.append(h+'int f(void* a, int b, int c, Rq* p) { %s }\n// as ._Z1fPviiP2Rq %s\n'%(b.replace('CALL',call),a))
    r,D=bat.score(a,O); 
    from collections import Counter
    k=min(range(len(r)),key=lambda i:r[i]); print(a,sorted(Counter(r).items()),k,O[k][-420:]); go(a,[O[k]])
