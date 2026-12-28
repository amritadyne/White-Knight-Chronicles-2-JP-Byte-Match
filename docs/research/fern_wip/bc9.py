import ast
exec(open(__import__('os').environ['S']+'/bd5.py').read().split('Y=[];lab')[0])
P0=P0.replace('struct Mb { char b[56]; ~Mb() __asm__("fn_000886a8"); };\n','extern "C" void fn_000886a8(void*);\nextern "C" void fn_00088658(void*, const char*);\nextern "C" void fn_00082384(void*, const char*);\nstruct E0 { ~E0() { } };\nstruct Mb : E0 { char b[56]; Mb(const char* s) { fn_00088658(this, s); } ~Mb() { fn_000886a8(this); } };\n')
IN=[': first(0), last(0), cnt(0), cap(0) { }','{ first = 0; last = 0; cnt = 0; cap = 0; }','{ cap = 0; first = 0; last = 0; cnt = 0; }','{ cnt = 0; cap = 0; first = 0; last = 0; }','{ last = 0; first = 0; cap = 0; cnt = 0; }','{ cap = 0; cnt = 0; last = 0; first = 0; }','{ first = last = 0; cnt = cap = 0; }']
X0='struct X { B0 a; Mb m; B1 c; B2 d; u32 e; u8 f; X(); ~X() { fn_000845a8(this); } };\n%s\n'
CT=['X::X() : m("uskCStack") { f = 0; fn_00082384(this, "uskCMemory"); } ','X::X() : m("uskCStack"), f(0) { fn_00082384(this, "uskCMemory"); } ']
T=bat.target('00bd07bc'); Y=[];lab=[]
import re
OR=['first = 0; last = 0; cnt = 0; cap = 0;','cap = 0; cnt = 0; first = 0; last = 0;','cnt = 0; cap = 0; first = 0; last = 0;','last = 0; first = 0; cap = 0; cnt = 0;','cap = 0; cnt = 0; last = 0; first = 0;','first = last = 0; cnt = cap = 0;','cap = cnt = 0; last = first = 0;','cnt = cap = 0; first = last = 0;','cap = 0; first = 0; last = 0; cnt = 0;']
import random,time,sys
rnd=random.Random(int(sys.argv[1])); t0=time.time()
ZZ2=['this->zero();','this->init2();','this->zero2();']
def gen(g):
    h2=h.replace('    void check()','    void zero() { %s }\n    void zero2() { %s }\n    void init2() { zero(); }\n    OList() %s\n    void check()'%(OR[g['i2']],OR[g['i3']],'{ %s }'%OR[g['i1']] if g['i1']<9 else IN[0]),1)
    body=''
    for k in range(3):
        m=g['m%d'%k]; b=lay(k,g['p%d'%k],m,g['t%d'%k]); w=g['w%d'%k]; zz=ZZ2[g['z']]
        if w=='Q': b=re.sub(r'struct Q(\d) : (\w+) \{',lambda m:m[0]+' Q%s() { %s }'%(m[1],zz),b)
        elif w=='A': b=re.sub(r'struct A(\d) : ([^{]+) \{',lambda m:m[0]+' A%s() { %s }'%(m[1],zz),b)
        elif w=='K': b=re.sub(r'struct K(\d)_0 : (\w+) \{',lambda m:m[0]+' K%s_0() { %s }'%(m[1],zz),b)
        body+=b
    for k in range(3):
        e=g['e%d'%k]
        if e: body=re.sub(r'struct %s%d(_0)? : ([^{]+) \{'%('-AKQ'[e],k),lambda m:m[0][:-2]+', E0 {',body,count=1)
    X=''.join('%s.%s '%(n,zz.replace('this->','')) for n,k in (('a',0),('c',1),('d',2)) if g['w%d'%k]=='X')
    pre,post=('f = 0; ','') if g['f']==1 else ('','f = 0; ') if g['f']==2 else ('','')
    ct='X::X() : m("uskCStack")%s { %s%s%sfn_00082384(this, "uskCMemory"); }'%(', f(0)' if g['f']==0 else '',pre,X,post)
    if g['f']==3: ct='X::X() : m("uskCStack") { clr(); %sfn_00082384(this, "uskCMemory"); }'%X
    return h2+'typedef OList<OItem> L; typedef OItem I;\n'+P0+body+(X0%ct).replace('u8 f;',g['ty']+' f; void clr() { f = 0; }')
AX={'i1':range(10),'i2':range(9),'i3':range(9),'z':range(3),'f':range(4),'ty':['u8','bool','char']}
for k in range(3): AX.update({'e%d'%k:range(4),'m%d'%k:range(3),'p%d'%k:range(2),'t%d'%k:range(2),'w%d'%k:['Q','K','A','X','N']})
cur=dict(i1=0,i2=0,i3=0,z=0,f=0,ty='u8'); 
for k in range(3): cur.update({'e%d'%k:0,'m%d'%k:1,'p%d'%k:0,'t%d'%k:0,'w%d'%k:'Q'})
cur.update({'i1': 0, 'i2': 0, 'i3': 4, 'z': 1, 'f': 1, 'ty': 'bool', 'm0': 1, 'p0': 0, 't0': 0, 'w0': 'K', 'm1': 1, 'p1': 0, 't1': 0, 'w1': 'K', 'm2': 1, 'p2': 1, 't2': 0, 'w2': 'X'})
def ev(t):
    n,g=t
    try: z=gen(g)
    except Exception as e: return 9999,g,str(e)
    r=compf('_ZN1XC1Ev',n,z,['-O2']); return (bat.sc(T,r[1])+2*abs(len(r[1])-301) if r!='x' else 9999),g,z

base=dict(cur); base.update(ast.literal_eval([l for l in open(S+'/bc7.out') if '{' in l][-1].split(' ',1)[1])) if os.path.exists(S+'/bc7.out') else 0
base.update({'i1': 9, 'i2': 5, 'i3': 0, 'z': 2, 'f': 3, 'ty': 'bool', 'e0': 0, 'm0': 1, 'p0': 0, 't0': 0, 'w0': 'K', 'e1': 2, 'm1': 0, 'p1': 0, 't1': 0, 'w1': 'Q', 'e2': 0, 'm2': 1, 'p2': 0, 't2': 0, 'w2': 'X'})
C=[]
for w0,w1,w2,f,z,i1 in itertools.product('QKAXN','QKAXN','QKAXN',(0,1,2),(0,1),(0,9)):
    if (w0,w1,w2).count('N')>1: continue
    g=dict(base); 
    for k,w in enumerate((w0,w1,w2)): g.update({'m%d'%k:1,'p%d'%k:0,'t%d'%k:0,'e%d'%k:0,'w%d'%k:w})
    g.update(f=f,z=z,i1=i1,i2=0,i3=0,ty='u8'); C.append(g)
R=sorted(ThreadPool(3).map(ev,list(enumerate(C))),key=lambda r:r[0]); print(len(C))
for sc,g,z in R[:5]: print(sc,{k:g[k] for k in ('w0','w1','w2','f','z','i1')})
z=R[0][2]; open(S+'/bc8.cpp','w').write(z); import difflib
r=compf('_ZN1XC1Ev',1,z,['-O2'])[1]
for l in list(difflib.unified_diff(T,r,lineterm='',n=1))[:70]: print('  ',l)
