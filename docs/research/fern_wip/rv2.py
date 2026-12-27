import re,sys
from check import compile_texts,compare,reloc_masks
from common import Object,Original,load_functions
sys.path.insert(0,'tools')
import hkrefl
o,fs=Original(),load_functions()
T={}
for a in ('00c94920','00ec20e0','00d88764','00c910e0','00c96d8c'):
    t=open('build/try/refl/%s.cpp'%a).read(); t=t[:t.index('// as')]
    T[a,'base']=t
    L=t.split('\n')
    di=[i for i,l in enumerate(L) if l.startswith('static const struct { u32 m_0[')]
    def after(L):
        L=L[:]
        for i in reversed([i for i,l in enumerate(L) if l.startswith('static const struct { u32 m_0[')]):
            j=next((j for j in range(i,len(L)) if L[j].startswith('const hkTypeInfo')),None)
            if j is None: continue
            # is the data used before j?
            nm=re.search(r'\} (\w+) = ',L[i]).group(1)
            u=next((k for k in range(i+1,len(L)) if nm in L[k]),len(L))
            if u<j: continue
            l=L.pop(i); L.insert(j,l)
        return L
    def before(L):
        L=L[:]
        for i in [i for i,l in enumerate(L) if l.startswith('static const struct { u32 m_0[')]:
            j=next((j for j in range(i,-1,-1) if L[j].startswith('const hkTypeInfo')),None)
            if j is None: continue
            l=L.pop(i); L.insert(j,l); e=L.pop(i) if L[i].startswith('extern u32 g_') else None
            if e: L.insert(j,e)
        return L
    M='struct Me { const char* n; const void* c; const void* e; u8 t, s; short a; u16 f, o; const void* at; };\n'
    for nm,dec,q,kk in (('m1','static const Me','extern const void* ',''),('m2','static Me','extern const void* ',''),('m3','static const Me','extern const void* const ',''),('m4','Me','extern const void* ',''),('m5','static const Me','extern const u32& ','&')):
        def rep(m):
            off=int(m[1])*4; k,r=divmod(off,24); g=kk+m[3]
            f=['"a"','0','0','1','0','0','0','4','0']; f[{0:0,4:1,8:2,20:8}.get(r,2)]=g
            return '%s %s[] = { %s{%s} };'%(dec,m[2],'{"b", 0, 0, 1, 0, 0, 0, 8, 0}, '*k,', '.join(f))
        u=re.sub(r'static const struct \{ u32 m_0\[(\d+)\]; u32 m_last; \} (\w+) = \{ \{1, 2\}, (g_\w+) \};',rep,T[a,'base']).replace('extern u32 ',q).replace('&data_','data_')
        k=u.index('\nextern'); T[a,nm]=u[:k+1]+M+u[k+1:]
r=compile_texts(T,hkrefl.FLAGS.split())
for k,x in r.items():
    if isinstance(x,str): print(k,x[:200]); continue
    ob=Object(x); a=int(k[0],16)
    for name,sec,st,size in ob.functions():
        if name==hkrefl.SYMBOL:
            f,ex=compare(ob.section_bytes(sec)[st:st+size],o.read(a,fs[a]),reloc_masks(ob,sec,st,size)); print(k,round(f,2),ex)
