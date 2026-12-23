import ch7; from ch7 import *
old=dict(C); C.clear()
for x in ('00b6d0b4','00b6d6ac'): C[x]=[(l,s.replace('int a, b; };','u32 a, b; };')) for l,s in old[x]]
def lv(s): return s.replace('struct L1 :','struct L0 : stub_C { virtual ~L0() {} };\nstruct L1 :').replace('L1 : stub_C','L1 : L0')
for x in ('00b51800','00b51cb8','00b55028','00b5159c'): C[x]=[(l,lv(s)) for l,s in old[x]]
for x in ('00b55028','00b5159c'):
    t=C[x][0][1]; h=t[:t.index('T::T(')]; e='\n// as ._ZN1TC1EP2RxiiPK2S8i %s\n'%x; A='T::T(Rx* p, int, int v, const S8* s, int n) : L1(p, v) '
    C[x]+=[('c',h+A+'{ if (n) { a.p = (S8*)fn_00b2e4dc(n * 8, 16); a.n = n; } for (u32 i = 0; i < (u32)n; i++) a[i] = s[i]; }'+e),
     ('d',h+A+'{ if (n) { a.al(n); for (u32 i = 0; i < (u32)n; i++) a[i] = s[i]; } }'+e),('e',h+A+'{ if (n) { a.al(n); for (int i = 0; i != n; i++) a[i] = s[i]; } }'+e),
     ('f',h+A.replace('v) ','v), a(n) ')+'{ for (int i = 0; i < (int)a.n; i++) a[i] = s[i]; }'+e),
     ('g',h+A.replace('v) ','v), a(n) ').replace('int n)','u32 n)')+'{ for (u32 i = 0; i < n; i++) a[i] = s[i]; }'+e.replace('8i','8j'))]
AL='void al(u32 m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } '
for x in list(C): C[x]=[(l,s.replace('Pn() : p(0)',AL+'Pn() : p(0)')) for l,s in C[x]]
for x in ('00b6eca4','00b6ee28','00b6efac','00b6f130','00b6f2b4','00b6f438'):
    t=old[x][0][1].replace('Pn() : p(0)',AL+'Pn() : p(0)'); g=re.search(r'fn_00b(0\w{4})\(y',t).group(1)
    h=t[:t.index('T::T(')]; e='\n// as ._ZN1TC1EP2SrP1Y %s\n'%x
    r=[]
    for q,(I,B) in enumerate((('',' a[i] = k; if (k == -1) a[i] = n;'),('','if (k == -1) a[i] = n; else a[i] = k;'),('','if (k != -1) a[i] = k; else a[i] = n;'),('','a[i] = k == -1 ? n : k;'),('','a[i] = k != -1 ? k : n;'))):
        for w,(p1,p2) in enumerate((('if (n) { a.al(n);',' }'),('if (n) a.al(n);',''),('if (n) a.al(n); if (n > 0)',''))):
            for ty in ('int','u32'):
                r.append(('%d%d%s'%(q,w,ty),h+'T::T(Sr* s, Y* y) { %s n = s->t->n; %s for (%s i = 0; i != n; i++) { int k = fn_00b%s(y, s->t->v[i]->nm); %s }%s }'%(ty,p1,ty,g,B,p2)+e))
    C[x]=r
if __name__=='__main__': run({k:v for k,v in C.items() if len(sys.argv)<2 or k in sys.argv[1:]},45)
