# fv.py SECS ADDR...: the cache insert for struct values
import sys; AV=sys.argv[1:]; sys.argv=['x','0']
import c57; from c57 import *
VT={'00bee708':'struct resource_ref { u32 a, b, c; };','00bf0c84':'struct resource_ref { u32 a, b; u16 c, d; };',
'00c0ab88':'struct resource_ref { u64 a[17]; };','00c0b534':'struct resource_ref { u64 a[9]; };','00c0a108':'struct resource_ref { u32 a[56]; };'}
V84={'p':'struct resource_ref { u32 a, b; u16 c, d; };','c':'struct resource_ref { u32 a, b; u16 c, d; resource_ref(const resource_ref& o) : a(o.a), b(o.b), c(o.c), d(o.d) {} };','ca':'struct resource_ref { u32 a, b; u16 c, d; resource_ref(const resource_ref& o) : a(o.a), b(o.b), c(o.c), d(o.d) {} resource_ref& operator=(const resource_ref& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; } };','a':'struct resource_ref { u32 a, b; u16 c, d; resource_ref& operator=(const resource_ref& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; } };','n':'struct pr_ { u16 c, d; }; struct resource_ref { u32 a, b; pr_ p; };','a2':'struct resource_ref { u32 a, b; u16 c, d; resource_ref& operator=(const resource_ref& o) { a = o.a; b = o.b; d = o.d; c = o.c; return *this; } };'}
def vo_(m): return re.sub(r' resource_ref\(\) \{\}.*?(?= resource_ref& operator)','',vs_(m))
def vs_(m,order=None,pre=''):   # members 'type name[:bits]' -> value struct with member-wise copies
    n=[x.split()[-1].split(':')[0] for x in m]; n=n if order is None else [n[i] for i in order]
    c=' '.join('%s = o.%s;'%(x,x) for x in n)
    return pre+'struct resource_ref { '+' '.join(x+';' for x in m)+' resource_ref() {} resource_ref(const resource_ref& o) { '+c+' } resource_ref& operator=(const resource_ref& o) { '+c+' return *this; } };'
_m=['u32 a','u32 b','u32 c','u16 d','u16 e','u8 f','u32 g','u32 h']; VT['00bf1610']=vs_(_m); VT['00bf1610b']=vs_([x.replace('u8','bool') for x in _m]); VT['00bf1610p']='struct resource_ref { u32 a, b, c; u16 d, e; u8 f; u32 g, h; };'
_m=['u32 a','u32 b','u32 c','u32 d','u32 e','u32 f']; VT['00c08d30']=vs_(_m); VT['00c08d30p']='struct resource_ref { u32 a, b, c, d, e, f; };'; VT['00c08d30q']='struct pr_ { u32 x, y; };\nstruct resource_ref { u32 a, b; pr_ c, d; };'; VT['00c08d30r']='struct pr_ { u32 x, y; };\nstruct resource_ref { pr_ a, c, d; };'
VT['00c08d30s']='struct q4 { u32 a, b, c, d; }; struct resource_ref { q4 v; u32 e; u8 f; };'
VT['00c08d30t']='struct q4 { float a, b, c, d; }; struct resource_ref { q4 v; u32 e; u8 f; };'
VT['00c08d30u']='struct q4 { u32 a, b, c, d; }; struct resource_ref { q4 v; u32 e; bool f; };'
_m=['u32 a','u8 b','u8 c','u32 d:1','vector float q']; VT['00c0bee0']=vs_(_m); VT['00c0bee0b']=vs_(['u32 a','bool b','bool c','u16 d:1','vector float q']); VT['00c0bee0c']=vs_(['u32 a','bool b','bool c','u8 d:1','vector float q']); VT['00c0bee0d']=vs_(['u32 a','bool b','bool c','bool d:1','vector float q']); VT['00c0bee0o']=vo_(['u32 a','u8 b','u8 c','u32 d:1','vector float q']); VT['00c0bee0q']=vo_(['u32 a','bool b','bool c','bool d:1','vector float q']); VT['00c0bee0p']='struct resource_ref { u32 a; u8 b, c; u32 d : 1; vector float q; };'
CC=' resource_ref(const resource_ref& o) : a(o.a), b(o.b), c(o.c), d(o.d) {}'
B_='struct resource_ref { u32 a, b; u16 c, d;'
def asg(o): return ' resource_ref& operator=(const resource_ref& o) { '+' '.join('%s = o.%s;'%(x,x) for x in o)+' return *this; }'
import itertools as _i
for o in _i.permutations('abcd'): V84['o'+''.join(o)]=B_+CC+asg(o)+' };'
V84['bf']='struct resource_ref { u32 a, b; u32 c : 16; u32 d : 16; };'
V84['i']='struct resource_ref { u32 a, b; u16 c, d; resource_ref(const resource_ref& o) { a = o.a; b = o.b; c = o.c; d = o.d; }'+asg('abcd')+' };'
V84['set']='struct resource_ref { u32 a, b; u16 c, d; void set(u32 a_, u32 b_, u16 c_, u16 d_) { a = a_; b = b_; c = c_; d = d_; } resource_ref(const resource_ref& o) { set(o.a, o.b, o.c, o.d); } resource_ref& operator=(const resource_ref& o) { set(o.a, o.b, o.c, o.d); return *this; } };'
V84['seta']='struct resource_ref { u32 a, b; u16 c, d; void set(u32 a_, u32 b_, u16 c_, u16 d_) { a = a_; b = b_; c = c_; d = d_; }'+CC+' resource_ref& operator=(const resource_ref& o) { set(o.a, o.b, o.c, o.d); return *this; } };'
V84['self']=B_+CC+' resource_ref& operator=(const resource_ref& o) { if (this != &o) { a = o.a; b = o.b; c = o.c; d = o.d; } return *this; } };'
V84['ptr']=V84['ca'].replace('u32 a, b;','u32 a; void* b;')
V84['pta']=V84['ca'].replace('u32 a, b;','void* a; u32 b;')
V84['ptab']=V84['ca'].replace('u32 a, b;','void* a; void* b;')
IP={'v':[],'r':[('int init(int id, u32 n, resource_ref value, bool grow)','int init(int id, u32 n, const resource_ref& value, bool grow)')]}
SV={'-':[],'rr':[('int resize(u32 n) { return init(group, n, none, grows); }','int resize(u32 n) { return init(group, n, resource_ref(none), grows); }')],'l':[('int resize(u32 n) { return init(group, n, none, grows); }','int resize(u32 n) { resource_ref v = none; return init(group, n, v, grows); }')]}
GG='group = id;\n        grows = grow;\n        none = value;'
SO={'-':[],'ngr':[(GG,'none = value; group = id; grows = grow;')],'gnr':[(GG,'group = id; none = value; grows = grow;')],'nrg':[(GG,'none = value; grows = grow; group = id;')],'rgn':[(GG,'grows = grow; group = id; none = value;')]}
FR='if (base != 0) fn_0002b8ec(mem_pool(group), base, bytes(old) & ~1);'
AL='void* m = fn_0002b9a0(mem_pool(id), all, 0);'
PFN='\nstruct cache {\n'; PHL='\nstatic inline void pool_free(int id, void* p, u32 n) { fn_0002b8ec(mem_pool(id), p, n); }\nstatic inline void* pool_alloc(int id, u32 n) { return fn_0002b9a0(mem_pool(id), n, 0); }\nstruct cache {\n'
OL='static inline void pool_free(int id, void* p, u32 n) { fn_0002b8ec(mem_pool(id), p, n); }\nstatic inline void* pool_alloc(int id, u32 n) { return fn_0002b9a0(mem_pool(id), n, 0); }\n'
PX=[(OL,''),(PFN,PHL)]
SL={'-':[],'f':PX+[(FR,'if (base != 0) pool_free(group, base, bytes(old) & ~1);')],'a':PX+[(AL,'void* m = pool_alloc(id, all);')],'fa':PX+[(FR,'if (base != 0) pool_free(group, base, bytes(old) & ~1);'),(AL,'void* m = pool_alloc(id, all);')],
'd':[(FR,'if (base != 0) drop(base, old);'),('    void grow(u32 n) {','    void drop(cache_entry* b, u16 n) { fn_0002b8ec(mem_pool(group), b, bytes(n) & ~1); }\n    void grow(u32 n) {')],
'nl':[('if (!resize(n)) return;','if (!init(group, n, none, grows)) return;')]}
RL='fn_0002b8ec(mem_pool(group), block->base, bytes(size) & ~1);'
for _k,_b in (('Rfa','fa'),('Rf','f'),('Ra','a'),('R','-')): SL[_k]=(SL[_b] or PX)+[(RL,'pool_free(group, block->base, bytes(size) & ~1);')]
SL['M']=[(RL,'free_(block->base, size);'),(FR,'if (base != 0) free_(base, old);'),('    void grow(u32 n) {','    void free_(void* b, u16 n) { fn_0002b8ec(mem_pool(group), b, bytes(n) & ~1); }\n    void grow(u32 n) {')]
SL['Ma']=SL['M']+PX+[(AL,'void* m = pool_alloc(id, all);')]
RB='{ if (block->base != 0) fn_0002b8ec(mem_pool(group), block->base, bytes(size) & ~1); };'
_h='    void release() {'
SL['Q']=[(RL,'free_block();'),(_h,'    void free_block() { fn_0002b8ec(mem_pool(group), block->base, bytes(size) & ~1); }\n'+_h)]
SL['Qi']=[(RB,'free_block();'),(_h,'    void free_block() { if (block->base != 0) fn_0002b8ec(mem_pool(group), block->base, bytes(size) & ~1); }\n'+_h)]
for _k in ('Q','Qi'):
    SL[_k+'a']=SL[_k]+SL['a']; SL[_k+'fa']=SL[_k]+SL['fa']
    SL[_k+'m']=SL[_k]+[(AL,'void* m = alloc_(id, all);'),(_h,'    static void* alloc_(int id, u32 n) { return fn_0002b9a0(mem_pool(id), n, 0); }\n'+_h)]
_fb='    void free_block0() { fn_0002b8ec(mem_pool(group), block->base, bytes(size) & ~1); }\n'
SL['W']=[(RL,'free_block();'),(_h,_fb+'    void free_block() { free_block0(); }\n'+_h)]
SL['W3']=[(RL,'free_block();'),(_h,_fb+'    void free_block1() { free_block0(); }\n    void free_block() { free_block1(); }\n'+_h)]
for _k in ('W','W3'):
    SL[_k+'a']=SL[_k]+SL['a']; SL[_k+'m']=SL[_k]+[(AL,'void* m = alloc_(id, all);'),(_h,'    static void* alloc_(int id, u32 n) { return fn_0002b9a0(mem_pool(id), n, 0); }\n'+_h)]
    SL[_k+'fa']=SL[_k]+SL['fa']
for _k in ('-','nl','Q','Qi','W','W3','R'): SL['N'+_k]=(SL[_k] or [])+[('__attribute__((always_inline)) int init','int init')]
AXV=AX[:10]+[IP,SV,SO,SL]
TV=['-']
def mkv(a,post=lambda s:s):
    def f(k):
        s=src3(k[:10],lambda s:s)
        if s is None: return None
        try: return post(rp(s,('typedef u32 resource_ref;',VT[a]),*IP[k[10]],*SV[k[11]],*SO[k[12]],*SL[k[13]]))
        except AssertionError: return None
    return f
SVS=[('A','r','nn2','A',('y','yy','k'),'-','n2','ref','rq','ref','v','-','gnr','nl'),('b2','m4','-','c',('zi','-','-'),'-','n2','ref','rq','u32','v','rr','gnr','-'),('A', 'm4', '-', 'A', ('w', 'y', 'k'), '-', 'u', 'ref', 'kv', 'ref', 'v', 'l', 'gnr', 'nl')]+[k+(i,j,o,l) for k in (('A','r','nn','A',('y','yy','-'),'-','a','-','-','ref'),('q2','r','nn2','d',('z','yy','-'),'-','a','-','rq','u32'),('A','r','nn2','A',('y','yy','k'),'-','n2','ref','rq','ref'),('b2','m4','nc','e',('y','yy','k'),'-','u','ref','kv','val'),('b1','-','c3','c',('y','yy','k'),'d','u','ref','kv','ref')) for i in ('v',) for j in ('-','rr') for o in SO for l in SL]
if __name__=='__main__':
    if AV[1]=='84':
        VT['00bf0c84']=V84[AV[2]]; print(AV[2]); climb5('00bf0c84','00bd4e7c',mkv('00bf0c84'),AXV,SVS[:60],float(AV[0])); AV=AV[:1]
    for a in AV[1:]: climb5(a,'00bd4e7c',mkv(a),AXV,SVS,float(AV[0]))
