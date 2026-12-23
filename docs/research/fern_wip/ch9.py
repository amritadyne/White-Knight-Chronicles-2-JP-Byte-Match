import ch8; from ch8 import *
o8=dict(C); C.clear()
RS={'r1':'void rs(u32 m) { if (m != n) { if (p) fn_00b2e380(p, n * sizeof(T)); p = m ? (T*)fn_00b2e4dc(m * sizeof(T), 16) : 0; n = m; } } ',
'r2':'void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; if (m) p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } ',
'r3':'void rs(u32 m) { if (m > n) { T* q = (T*)fn_00b2e4dc(m * sizeof(T), 16); if (p) fn_00b2e380(p, n * sizeof(T)); p = q; n = m; } } ',
'r4':'void rs(u32 m) { if (m == n) return; T* q = m ? (T*)fn_00b2e4dc(m * sizeof(T), 16) : 0; if (p) fn_00b2e380(p, n * sizeof(T)); p = q; n = m; } ',
'r5':'void rs(u32 m) { if (m == 0) return; p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } ',
'r6':'void rs(u32 m) { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } ',
'r7':'void rs(u32 m) { if (m) { T* q = (T*)fn_00b2e4dc(m * sizeof(T), 16); if (q) { p = q; n = m; } } } '}
for x,sg,A,ls in (('00b5159c','._ZN1TC1EP2RxiiPK2S8i','T::T(Rx* p, int, int v, const S8* s, int n) : L1(p, v) ',('for (u32 i = 0; i < (u32)n; i++) a[i] = s[i];','for (int i = 0; i < (int)a.n; i++) a[i] = s[i];','for (u32 i = 0; i < a.n; i++) a[i] = s[i];','for (int i = 0; i != n; i++) a[i] = s[i];')),
  ('00b6eca4','._ZN1TC1EP2SrP1Y','T::T(Sr* s, Y* y) ',tuple('for (%s i = 0; i %s n; i++) { int k = fn_00b0b3f0(y, s->t->v[i]->nm); if (k == -1) %s else %s }'%(ty,c,p,q) for ty in ('int','u32') for c in('<','!=') for p,q in (('a[i] = n;','a[i] = k;'),)))):
    t=o8[x][0][1]; h=t[:t.index('T::T(')]; r=[]
    for k,b in RS.items():
        for j,l in enumerate(ls):
            pre='int n = s->t->n; ' if 'eca4' in x else ''
            r.append((k+str(j),h.replace('void al(',b+'void al(')+A+'{ %sa.rs(n); %s }\n// as %s %s\n'%(pre,l,sg,x)))
            if pre and 'u32 i' in l: r.append((k+str(j)+'u',h.replace('void al(',b+'void al(')+A+'{ u32 n = s->t->n; a.rs(n); %s }\n// as %s %s\n'%(l,sg,x)))
    C[x]=r
if __name__=='__main__':
    flags(['-O3'])
    for a,sp in C.items(): go(a,sp,8,30)
