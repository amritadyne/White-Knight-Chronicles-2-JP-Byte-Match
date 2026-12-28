import os,re,itertools,swd,bat
from multiprocessing.pool import ThreadPool
S=os.environ['S']; s=open('src/game/hkpConstraintConstructionKit.cpp').read(); H=s[:s.index('static inline int setA')]
fl=['-O3','-fno-strict-aliasing','-fno-exceptions']
HV=re.search(r'struct hkVector4 \{.*?\n',H).group(0)
V2=[HV,
 'struct hkVector4 { vf4 v; hkVector4() {} hkVector4(const hkVector4& o) : v(o.v) {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; } float& operator()(int i) { return ((float*)&v)[i]; } hkVector4(float x, float y, float z, float w) { set(x, y, z, w); } void set(float x, float y, float z, float w) { float* p = (float*)&v; p[0] = x; p[1] = y; p[2] = z; p[3] = w; } };\n',
 'struct hkVector4 { union { vf4 v; float f[4]; }; hkVector4() {} hkVector4(const hkVector4& o) : v(o.v) {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; } hkVector4(float x, float y, float z, float w) { f[0] = x; f[1] = y; f[2] = z; f[3] = w; } void set(float x, float y, float z, float w) { f[0] = x; f[1] = y; f[2] = z; f[3] = w; } };\n',
 'struct hkVector4 { vf4 v; hkVector4() {} hkVector4(const hkVector4& o) : v(o.v) {} hkVector4& operator=(const hkVector4& o) { v = o.v; return *this; } hkVector4(float x, float y, float z, float w) { __attribute__((aligned(16))) float f[4] = { x, y, z, w }; v = *(vf4*)f; } void set(float x, float y, float z, float w) { __attribute__((aligned(16))) float f[4] = { x, y, z, w }; v = *(vf4*)f; } };\n']
B=['hkVector4 q(FF, GG, 0.0f, 0.0f); int i = t->s->data.getSize(); t->s->data.pushBack(q);','int i = t->s->data.getSize(); hkVector4 q(FF, GG, 0.0f, 0.0f); t->s->data.pushBack(q);','hkVector4 q; q.set(FF, GG, 0.0f, 0.0f); int i = t->s->data.getSize(); t->s->data.pushBack(q);','int i = t->s->data.getSize(); hkVector4 q; q.set(FF, GG, 0.0f, 0.0f); t->s->data.pushBack(q);','int i = push(t, hkVector4(FF, GG, 0.0f, 0.0f));','int i = pushv(t, hkVector4(FF, GG, 0.0f, 0.0f));','int i = t->s->data.getSize(); t->s->data.pushBack(hkVector4(FF, GG, 0.0f, 0.0f));','hkVector4 q(FF, GG, 0.0f, 0.0f); hkVector4 r = q; int i = t->s->data.getSize(); t->s->data.pushBack(r);','hkVector4 q(FF, GG, 0.0f, 0.0f); hkVector4 r; r = q; int i = t->s->data.getSize(); t->s->data.pushBack(r);','hkVector4 q; q.set(FF, GG, 0.0f, 0.0f); int i = push(t, q);','Scheme* c = t->s; hkVector4 q(FF, GG, 0.0f, 0.0f); int i = c->data.getSize(); c->data.pushBack(q);','hkArray<hkVector4>& d = t->s->data; int i = d.getSize(); hkVector4 q(FF, GG, 0.0f, 0.0f); d.pushBack(q);','hkVector4 q(FF, GG, 0.0f, 0.0f); hkArray<hkVector4>& d = t->s->data; int i = d.getSize(); d.pushBack(q);']
C=['t->s->commands.pushBack(NN); t->s->commands.pushBack(b);','cmd(t, NN, b);','t->s->commands.pushBack(NN); int bb = b; t->s->commands.pushBack(bb);']
A=['t->s->add(SZ);','{ Scheme* z = t->s; z->size += S0; z->solver += S1; z->jacobian += S2; }']
PB=[None,'void pushBack(const T& t) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n] = t; n++; }','void pushBack(T t) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; }','void pushBack(const T& t) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); T* p = d + n; *p = t; n++; }']
FN={'00e7281c':(21,0,'64, 1, 2'),'00e7348c':(17,1,'48, 1, 1')}
J=[]
for a,(nn,two,sz) in FN.items():
    for v,b,c,ad,pb,ty in itertools.product(range(4),range(len(B)),range(3),range(2),range(4),('u8','int')):
        if ad and (v or pb): continue
        h=H.replace(HV,V2[v])
        if PB[pb]: h=re.sub(r'void pushBack\(const T& t\) \{.*?t; \}',lambda m:PB[pb],h,1)
        x=h+'extern "C" int fn_%s(Kit* t, %s b, float f%s) { '%(a,ty,', float g' if two else '')+C[c].replace('NN',str(nn))+' '+B[b].replace('FF','f').replace('GG','g' if two else '0.0f')+' '+A[ad].replace('SZ',sz).replace('S0',sz.split(',')[0]).replace('S1',sz.split(',')[1]).replace('S2',sz.split(',')[2])+' return i; }\n'
        J.append((a,x,(v,b,c,ad,pb,ty)))
def g(t):
    k,(a,x,n)=t
    try: q=swd.compf('fn_'+a,k,x,fl)
    except TypeError: q='x'
    return (bat.sc(bat.target(a),q[1]) if q!='x' else 9999,a,n,k)
R=sorted(ThreadPool(4).map(g,list(enumerate(J))))
for a in FN:
    r=[r for r in R if r[1]==a]; print(r[:5])
    for c in range(6): print(c,[(k_,[x[0] for x in r if x[2][c]==k_][0]) for k_ in sorted(set(x[2][c] for x in r))])
    open(S+'/kc_%s.cpp'%a,'w').write(J[r[0][3]][1])
print(swd.ERR[:1])
