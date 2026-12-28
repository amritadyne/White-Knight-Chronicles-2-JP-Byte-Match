from k3 import *
import os
S=os.environ['S']
print('-----')
CM='// Pool of 112-byte records: set-up and tear-down with the engine\'s block handles.\n'
fs=[]
KK=['struct K { void* a; u32 b, c; K(int) __asm__("fn_0002b48c"); };','struct K { u32 a, b, c; K(int) __asm__("fn_0002b48c"); };','struct K { void* a; void* b; u32 c; K(int) __asm__("fn_0002b48c"); };']
for k,ps,b0,rt,o,wr in itertools.product(KK,('Rec*','void*','u32'),('if (c->n == 0 || a) return R0;','if (!c->n) return R0; if (a) return R0;'),('int','bool'),('ff = 0; cnt = c->n; tag = c->tag; w = c->w;','cnt = c->n; ff = 0; tag = c->tag; w = c->w;','tag = c->tag; ff = 0; cnt = c->n; w = c->w;','w = c->w; tag = c->tag; cnt = c->n; ff = 0;','cnt = c->n; tag = c->tag; w = c->w; ff = 0;'),('AL(K(c->tag), c->n * 112 & ~15, 0)','Al(K(c->tag), c->n * 112)','Al2(c->tag, c->n * 112)')):
    s=k+'\nstruct Rec { char c[112]; };\nextern "C" void* fn_0002b9a0(K, u32, int);\nstatic inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n & ~15, 0); }\nstatic inline void* Al2(int t, u32 n) { return fn_0002b9a0(K(t), n & ~15, 0); }\nstruct Cfg { int tag; u32 z; u32 w; u16 n; bool ext; };\nstruct P { u32 v; u32 ff; u32 cnt; int tag; PS a; u32 w; RT init(const Cfg* c) { B0 if (c->ext) { a = (PS)AA; if (!a) return R0; } OO return 1; } };\nextern "C" RT @(P* p, const Cfg* c) { return p->init(c); }\n'
    fs.append(s.replace('PS',ps).replace('B0',b0).replace('RT',rt).replace('R0','0').replace('OO',o).replace('AA',wr.replace('AL','fn_0002b9a0')))
fs=[f.replace('u32 z; u32 w;','u32 z; %s w;'%t).replace('PS a; u32 w;','PS a; %s w;'%t).replace('a; u32 w;','a; %s w;'%t).replace('u32 ff;','%s ff;'%q) for f in fs[::3] for t in ('void*','float*') for q in ('u32','void*','Rec*')]
r=G('00bdd8e8',fs,D=40,th=2)
if r[0]==0: open(S+'/q3/sg_00bdd8e8.cpp','w').write(CM+r[3])
