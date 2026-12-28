import os,itertools,sys
from swd import *
import bat,difflib
from multiprocessing.pool import ThreadPool
S=os.environ['S']
b0=open('src/game/sg_00bdf03c.cpp').read(); b0=b0[:b0.index('static inline RefItem make_item')].replace(' ~RefItem() {}','')
NEW='''    void* operator new(__SIZE_TYPE__ s) { return fn_000f3574(0, 4 + 8 * 2, 16); }
    void operator delete(void* p) { fn_000f3500(0, p, 4 + 8 * 2); }
'''
DEF=['template <int N> struct Items { RefItem e[N]; };\nstruct RB { int n; Items<2> i; @C\n'+NEW+'    RefItem& at(int k) { return i.e[k]; } };\n',
'template <int N> struct Items { RefItem e[N]; Items() {} };\nstruct RB { int n; Items<2> i; @C\n'+NEW+'    RefItem& at(int k) { return i.e[k]; } };\n',
'template <int N> struct Items { RefItem e[N]; Items() {} RefItem& operator[](int k) { return e[k]; } };\nstruct RB { int n; Items<2> i; @C\n'+NEW+'    RefItem& at(int k) { return i[k]; } };\n',
'struct RH { int n; RH() : n(0) {} };\nstruct RB : RH { RefItem e[2]; @C\n'+NEW+'    RefItem& at(int k) { return e[k]; } };\n',
'struct RH { int n; RefItem e[2]; RH() : n(0) {} };\nstruct RB : RH { @C\n'+NEW+'    RefItem& at(int k) { return e[k]; } };\n',
'struct RH { int n; RefItem e[2]; RH() : n(0) {} };\nstruct RK : RH { };\nstruct RB : RK { @C\n'+NEW+'    RefItem& at(int k) { return e[k]; } };\n',
'struct RB { int n; RefItem e[2]; @C\n'+NEW+'    RefItem& at(int k) { return e[k]; } };\n']
CT=['RB() : n(0) { }','RB() { n = 0; }','RB() { }']
RET=['RB* z = new RB; z->n = 0; z->at(0) = RefItem(ka, *a); z->at(1) = RefItem(kb, *b); return z;',
'const RefItem& x = RefItem(ka, *a); const RefItem& y = RefItem(kb, *b); RB* z = new RB; z->n = 0; z->at(0) = x; z->at(1) = y; return z;',
'return mk(RefItem(ka, *a), RefItem(kb, *b));','return new RB(RefItem(ka, *a), RefItem(kb, *b));','return new RB(RefItem(ka, *a), RefItem(kb, *b));']
MK='static inline RB* mk(@A) { RB* z = new RB; z->n = 0; z->at(0) = s; z->at(1) = t; return z; }\n'
AR=['const RefItem& s, const RefItem& t','RefItem s, RefItem t']
C2=['RB(@A) { n = 0; at(0) = s; at(1) = t; }','RB(@A) { n = 0; set(s, t); } void set(@A) { at(0) = s; at(1) = t; }','RB(@A) { init(s, t); } void init(@A) { n = 0; at(0) = s; at(1) = t; }']
def gens():
    for d,r,ar in itertools.product(range(len(DEF)),range(5),AR):
        for c in (CT if r<3 else C2):
            if ar!=AR[0] and r<2: continue
            if 'n(0)' in c and 'RB : R' in DEF[d]: continue
            s=b0+DEF[d].replace('@C',c)+(MK if r==2 else '')+'extern "C" RB* @(const Arr* a, const Arr* b, int ka, int kb) { %s }\n'%RET[r]
            yield (d,r,c[:30],ar[:12]),s.replace('@A',ar)
if __name__=='__main__':
  for a in sys.argv[2:]:
    T=bat.target(a)
    def f(t):
        n,(c,s)=t
        r=compf('fn_'+a,n,s.replace('@','fn_'+a),['-O2']); return (bat.sc(T,r[1]),len(r[1]),c,s) if r!='x' else (9999,0,c,s)
    R=sorted(ThreadPool(2).map(f,list(enumerate(gens())))); print(a,len(T),len(R),[x[:3] for x in R[:4]],[e[-300:] for e in ERR[:1]])
    open(S+'/sf5_%s.cpp'%a,'w').write(R[0][3].replace('@','fn_'+a)); r=compf('fn_'+a,1,R[0][3].replace('@','fn_'+a),['-O2'])[1]
    for l in list(difflib.unified_diff(T,r,lineterm='',n=1))[:int(sys.argv[1])]: print('  ',l)
