# fr.py SECS SEED ADDR: cache insert with counted references as values; init out of line
import sys; ER9=sys.argv[1:]; sys.argv=['x','1']
import fv,ast; from fv import *
REF='''void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" { void fn_00bc3750(void* p); void fn_000f3500(void* heap, void* p, u32 size); }
struct RefBase { ~RefBase() {} };
struct RefArr { void* p; ~RefArr() { if (p) { fn_00bc3750(p); p = 0; } } };
struct RefItem { int k; RefArr a; };
static inline void ref_dec(volatile int* n) { --*n; }
static inline void ref_inc(volatile int* n) { ++*n; }
static inline int ref_get(volatile int* n) { return *n; }
template <int N> struct RefBlock : RefBase {
    int n;
    RefItem e[N];
    ~RefBlock() {}
    void operator delete(void* p) { fn_000f3500(0, p, 4 + 8 * N); }
    int release() { ref_dec(&n); return ref_get(&n); }
    void rel() { if (release() == 0) delete this; }
    void addref() { ref_inc(&n); ref_get(&n); }
};
template <int N> struct Ref {
    RefBlock<N>* p;
    void free() { if (p) { p->rel(); p = 0; } }
    Ref() { p = 0; }
    Ref(const Ref& o) { p = o.p; if (p) p->addref(); }
    ~Ref() { free(); }
    Ref& operator=(const Ref& o) {
        if (this != &o) { free(); p = o.p; if (p) p->addref(); }
        return *this;
    }
};
typedef Ref<1> resource_ref;'''
REF2='''extern "C" { void fn_00032f00(void* p); void fn_00032e9c(void* p); }
struct holder { void* p; };
struct resource_ref {
    holder* p;
    void free() { if (p) { fn_00032f00(p->p); p = 0; } }
    resource_ref() { p = 0; }
    resource_ref(const resource_ref& o) { p = o.p; if (p) fn_00032e9c(p->p); }
    ~resource_ref() { free(); }
    resource_ref& operator=(const resource_ref& o) {
        if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(p->p); }
        return *this;
    }
};'''
REFX=REF.replace('typedef Ref<1> resource_ref;','')+REF2.replace('resource_ref','href')+'''
struct resource_ref { Ref<1> a; href b; };'''
from fv import vs_
VX={'00bf243c':vs_(['u32 a','u32 b','u32 c']),'00bf243cp':vs_(['u32 a','void* b','void* c']),'00bf243cq':vs_(['void* a','u32 b','u32 c']),'00c02670':None}
R2A=('00bf5754','00bfc224','00bfce6c','00bf700c')
CF={'00bf243c':'00bf2058','00bf243cp':'00bf2058','00bf243cq':'00bf2058','00c02670':'00c0189c','00bf5754':'00bf5274','00bfc224':'00bfbd44','00bfce6c':'00bfc98c','00bf700c':'00bf6b2c','00c0018c':'00bffb5c','00c0102c':'00c009fc','00c0463c':'00c0400c','00c03730':'00c030bc'}
GT={'u8':'u8 id','int':'int id'}; RB9={'b':'bool','i':'int'}
CLL={'d':'if (!FN(this, group, n, none, grows)) return;','u':'if (!FN((cache*)&used, group, n, none, grows)) return;','r':'if (!resize(n)) return;'}
def frs(a):
    ini='fn_'+(CF[a] or '00c0018c')
    def h(k):
        s=src3(k[:10],lambda s:s)
        if s is None: return None
        try: s=rp(s,('typedef u32 resource_ref;',(VX[a] or REFX) if a in VX else REF2 if a in R2A else REF),*SO[k[10]],*SL[k[11]])
        except AssertionError: return None
        g,b,c=k[12:15]; fn=ini
        s=s.replace('extern "C" int fn_00bd4e7c(','extern "C" int fn_%s('%a,1) if 0 else s
        i,j=meth(s,'grow'); t=s[i:j]; m=re.search(r'if \(!(?:resize\(n\)|init\(group, n, none, grows\))\) return;',t)
        if not m: return None
        s=s[:i]+t.replace(m.group(0),CLL[c].replace('FN',fn))+s[j:]
        if c=='r':
            i,j=meth(s,'resize'); s=s[:i]+'int resize(u32 n) { return %s(this, group, n, none, grows); }'%fn+s[j:]
        m_='extern "C" {\nint fn_00bd4e7c('; assert m_ in s
        s=s.replace(m_,'extern "C" %s %s(cache* s, %s, u32 n, resource_ref value, bool grow);\n'%(RB9[b],fn,GT[g])+m_,1)
        return s
    return h
OPQ={'-':[],'r':[('if (this != &o) { free(); p = o.p; if (p) p->addref(); }\n        return','if (&o != this) { free(); p = o.p; if (p) p->addref(); }\n        return')],'e':[('if (this != &o) { free(); p = o.p; if (p) p->addref(); }\n        return *this;','if (this == &o) return *this; free(); p = o.p; if (p) p->addref();\n        return *this;')],'er':[('if (this != &o) { free(); p = o.p; if (p) p->addref(); }\n        return *this;','if (&o == this) return *this; free(); p = o.p; if (p) p->addref();\n        return *this;')]}
EST={'-':[],'d':[('e->set(key, *v);','e->key = key; e->value = *v;')],'p':[('e->set(key, *v);','e->setp(key, v);'),('    void set2(','    void setp(u32 k, const resource_ref* v) { key = k; value = *v; }\n    void set2(')],'rk':[('e->set(key, *v);','e->setk(key, *v);'),('    void set2(','    void setk(const u32& k, const resource_ref& v) { key = k; value = v; }\n    void set2(')],'c':[('e->set(key, *v);','const resource_ref& w = *v; e->set(key, w);')]}
def frq(a):
    f0=frs(a); f=(lambda k: (f0(k) or '').replace('typedef Ref<1>','typedef Ref<2>') or None) if a=='00c03730' else f0
    def h(k):
        s=f(k[:15])
        oq=[(x.replace('p->addref()','fn_00032e9c(p->p)'),y.replace('p->addref()','fn_00032e9c(p->p)')) for x,y in OPQ[k[15]]] if a in R2A else OPQ[k[15]]
        try: return s and rp(s,*oq,*EST[k[16]])
        except AssertionError: return None
    return h
AXR=AX[:10]+[SO,SL,GT,RB9,CLL,OPQ,EST]
if __name__=='__main__':
    a=ER9[2]; P9=[('A','r','nn2','A',('y','yy','k'),'-','n2','ref','rq','ref'),('A','r','nn','A',('y','yy','-'),'-','a','-','-','val'),('b5','i9','nc','-',('w','gk','k'),'-','n2','ref','kv','val'),('A','m2','nc','A',('y','g','-'),'-','a','-','rq','val'),('b2','m4','-','c',('zi','-','-'),'-','n2','ref','rq','u32'),('b1','-','c3','c',('y','yy','k'),'d','u','ref','kv','ref'),('b2','m4','nc','e',('y','yy','k'),'-','u','ref','kv','val')]
    ST=[p+('gnr',sl,g,'b',c) for p in P9 for sl in ('-','fa') for g in GT for c in CLL]
    s=frq(a)(ST[0]+('-','-')); r=compf('00bd4e7c',5,s,['-O2']) if s else 'none'
    if isinstance(r,str): print(r,ERR[-1:]); open(S+'/yr.cpp','w').write(s or ''); sys.exit()
    ko=[ast.literal_eval(l) for q in ('00c0018c','00c03730','00c0463c',a) if os.path.exists(S+'/b5_%s.txt'%q) for l in open(S+'/b5_%s.txt'%q)]; ko=[k if len(k)==17 else k+('-','-') for k in ko]; ST=[k[:15]+(o,e) for k in ko[:4]+ko[30:34]+ko[60:64]+ko[90:96] for o in OPQ for e in EST]+[k+('-','-') for k in ST[::3]]
    climb5(a,'00bd4e7c',frq(a),AXR,ST,float(ER9[0]),seed=int(ER9[1]))
