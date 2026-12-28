from m51 import *
fs=[];nms=[]
SET=O[0]
AL=[('static void* AL(const Cfg* c, u32 z) { return fn_0002b9a0(K(c->tag), c->n * z, 0); }','%s = AL(c, %d);',0),
('static void* AL(int t, u32 n) { return fn_0002b9a0(K(t), n, 0); }','%s = AL(c->tag, c->n * %d);',0),
('void* AL(const Cfg* c, u32 z) { return fn_0002b9a0(K(c->tag), c->n * z, 0); }','%s = AL(c, %d);',0),
('template <class T> static void AL(T*& p, const Cfg* c) { p = (T*)fn_0002b9a0(K(c->tag), c->n * sizeof(T), 0); }','AL(%s, c);',1),
('template <class T> static void AL(T*& p, int t, u32 n) { p = (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }','AL(%s, c->tag, c->n);',1),
('template <class T> static T* AL(const Cfg* c) { return (T*)fn_0002b9a0(K(c->tag), c->n * sizeof(T), 0); }','%s = AL<%s>(c);',2),
('template <class T> static T* AL(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }','%s = AL<%s>(c->tag, c->n);',2)]
TY=['T16','T16','T16','T16','u32','u8']
for (ad,ac,k),ga,ck,sw,at,al2 in itertools.product(AL,(0,1),range(3),(0,),(0,1),range(1,7)):
    def cal(i): return ac%((X[i],SZ[i]) if k==0 else X[i] if k==1 else (X[i],TY[i]))
    d='a_ = (%s*)fn_0002b9a0(K(c->tag), c->n * 16, 0);'%('T16' if k else 'void')
    al=' '.join([d]+[cal(i) for i in range(1,6)])
    A='a = (Rec*)fn_0002b9a0(K(c->tag), c->n * 112 & ~15, 0);'
    I={0:'int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext) { %s if (!a) return 0; } set(c); return 1; }'%A,
       1:'int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext) { %s if (!a) return 0; } %s return 1; }'%(A,SET),
       2:'bool init(const Cfg* c) { if (c->n == 0) return false; if (a) return false; if (c->ext) { %s if (!a) return false; } %s return true; }'%(A,SET),
       3:'int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext) { a = (Rec*)fn_0002b9a0(K(c->tag), (c->n * sizeof(Rec) + 0) & ~15, 0); if (a == 0) return 0; } v0i(); set(c); return 1; } void v0i() { }'%(),
       4:'int init(const Cfg* c) { int r = 0; if (c->n && !a) { if (c->ext) { %s if (!a) return r; } set(c); r = 1; } return r; }'%A}[ga]
    I=('void set(const Cfg* c) { %s } '%SET if not sw else 'inline void set(const Cfg* c); ')+I
    b=base(O[0]).replace('int init(',I+' int initz(')
    if sw: b+='void Pb::set(const Cfg* c) { %s }\n'%SET
    sep=' '.join('if (!%s) { destroy(); return 0; }'%x for x in X)
    g='if ('+' || '.join(X)+') return 0; '; i='if (!Pb::init(c)) return 0; '
    body=g+i+al+{0:' '+sep+' return 1;',1:' return chk();',2:' if (!a_) return bad(); if (!b_) return bad(); if (!c_) return bad(); if (!d_) return bad(); if (!e_) return bad(); if (!g_) return bad(); return 1;'}[ck]
    ptr='void *a_, *b_, *c_, *d_, *e_, *g_;' if not k else 'T16 *a_, *b_, *c_, *d_; u32* e_; u8* g_;'
    AD=ad if at else ''
    if not at: b=b.replace('struct Pb {','struct Pb { '+ad)
    x=W+KS+'struct T16 { u32 a, b, c, d; };\n'+b+'struct P : Pb { %s %s int chk() { %s return 1; } int bad() { destroy(); return 0; } int in(const Cfg* c) { %s } %s };\nextern "C" int @(P* p, const Cfg* c) { return p->in(c); }\n'%(ptr,AD,sep,body,'')
    if al2: x=x.replace('int in(','int @(').replace('extern "C" int @(P* p, const Cfg* c) { return p->in(c); }','').replace('int @(','int in(const Cfg* c); ',1) if 0 else x.replace('extern "C" int @(P* p, const Cfg* c) { return p->in(c); }','extern "C" int @(P* p, const Cfg* c) { return p->in(c); }\n'+''.join('int zz%d(Pb* p, const Cfg* c) { return p->init(c); }\n'%j for j in range(al2)))
    fs.append(x); nms.append((ad[:40],ga,ck,sw,at,al2))
R=rk(fs,nms); open(S+'/h_%s.cpp'%a,'w').write(fs[R[0][1]].replace('@','fn_'+a))
c={}
for r in R: c.setdefault(str(r[3]),(r[0],nms[r[1]]))
for k in sorted(c,key=lambda k:-sum(x==y for x,y in zip(eval(k),slots(T))))[:8]: print(k,c[k])
