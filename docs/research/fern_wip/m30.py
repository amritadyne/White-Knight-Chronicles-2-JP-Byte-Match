from k3 import *
import os
S=os.environ['S']
print('-----')
CM='// Table of slots linked by 1-based 16-bit indices (used list, free list).\n'
def Q(a,fs,**k):
    r=G(a,fs,**k)
    if r[0]==0: open(S+'/q3/sg_%s.cpp'%a,'w').write(CM+r[3])
    return r
DF='struct Ob { V0 virtual void run(u32, u32); };\n'.replace('V0',' '.join('virtual void v%d();'%i for i in range(14)))
EN='struct En { Ob* v; u32 k; u16 nx; u16 pv; };\nstruct Bl { En* d; };\n'
fs=[]
AT=['En* at(u16 i) const { return i ? &b->d[i - 1] : 0; }','En* at(u16 i) const { if (i == 0) return 0; return b->d + i - 1; }','En* at(u32 i) const { return i != 0 ? b->d + (i - 1) : 0; }','En* at(const u16& i) const { if (i) return &b->d[i - 1]; return 0; }']
LP=['for (En* e = t.at(t.hd); e; e = t.at(e->nx)) e->v->run(x, y);','En* e = t.at(t.hd); while (e) { e->v->run(x, y); e = t.at(e->nx); }','for (En* e = t.first(); e; e = t.next(e)) { Ob* o = e->v; o->run(x, y); }','for (En* e = t.first(); e != 0; e = t.next(e)) e->v->run(x, y);']
for a,l,w,ty in itertools.product(AT,LP,(0,1,2),('u32','void*')):
    s=DF.replace('u32, u32','%s, %s'%(ty,ty))+EN+'struct Ta { u16 hd, tl, n; u16 z[3]; Bl* b; %s En* first() const { return at(hd); } En* next(En* e) const { return at(e->nx); } };\nstruct T { char c[36]; Ta t; void go(X x, X y) { L } };\n'.replace('X',ty).replace('L',l)%a
    f={0:'extern "C" void @(T* p, X x, X y) { p->go(x, y); }\n',1:'extern "C" void @(T* p, X x, X y) { Ta& t = p->t; L }\n',2:'inline void all(Ta& t, X x, X y) { L }\nextern "C" void @(T* p, X x, X y) { all(p->t, x, y); }\n'}[w]
    fs.append(s+f.replace('X',ty).replace('L',l))
Q('00c2badc',fs,D=40)
K='struct K { void* a; u32 b, c; };\nstruct K0 { u32 a, b, c; K0(int) __asm__("fn_0002b48c"); K0() { } };\n'
fs=[]
for kt,cl,lp,tl,w,sz in itertools.product(('struct K { void* a; u32 b, c; K(int); };','struct K { u32 a, b, c; K(int); };'),('n = 0; n = 0;','b = 0; ex = 0; nn();'),('for (u32 i = 0; i < cap; i++) { p[i].init(df); }','for (u32 i = 0; i < cap; i++) p[i] = En(df);','for (u32 i = 0; i < cap; i++, p++) p->init(df);'),('f.clear(); u.clear(); cap = 0;','fz.clear(); u.clear(); cap = 0;'),(0,1),('cap * 14','cap * 12 + cap * 2')):
    if cl[0]=='n': continue
    s='extern "C" void fn_0002b8ec(struct K, void*, u32);\n'.replace('struct K','K')
    s=kt.replace('K(int);','K(int) __asm__("fn_0002b48c");')+'\n'+s
    s+='struct En { u32 v; u32 k; u16 nx; u16 pv; void init(u32 d) { pv = 0; nx = 0; v = d; k = 0; } };\nstruct Bl { En* d; };\nstruct Li { u16 hd, tl, n; void clear() { ORD } };\n'
    s+='struct Ta { Li u; Li f; Bl* b; u32 ex; u8 id; u8 q; u16 cap; u32 df; void close() { if (b) { En* p = b->d; %s if (b->d) fn_0002b8ec(K(id), b->d, (%s) & ~1); } b = 0; ex = 0; %s } };\n'%(lp,sz,tl.replace('fz','f'))
    s+={0:'struct T { u32 v; Ta t; };\nextern "C" void @(T* p) { p->t.close(); }\n',1:'struct T { u32 v; Ta t; };\nextern "C" void @(T* p) { Ta& t = p->t; t.close(); }\n'}[w]
    for o in ('n = 0; hd = 0; tl = 0;','hd = 0; tl = 0; n = 0;'): fs.append(s.replace('ORD',o))
Q('00c2c404',[f for f in fs if 'En(df)' not in f],D=60)
