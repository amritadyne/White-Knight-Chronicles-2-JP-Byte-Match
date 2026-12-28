from k3 import *
import os
S=os.environ['S']
print('-----')
KS='struct K { char* a; u32 b, c; K(int) __asm__("fn_0002b48c"); };\nstruct Rec { char c[112]; };\nextern "C" void* fn_0002b9a0(K, u32, int);\n'
KS+='struct Cfg { int tag; u32 z; void* w; u16 n; bool ext; };\n'
def base(o): return 'struct Pb { virtual void v0(); virtual void v1(); virtual void v2(); virtual void destroy(); void* ff; void* cnt; int tag; Rec* a; u16* w; static void* al(const Cfg* c, u32 z) { return fn_0002b9a0(K(c->tag), c->n * z, 0); } static void* al2(const Cfg* c, u32 z) { return fn_0002b9a0(K(c->tag), c->n * z & ~15, 0); } static void ap(const Cfg* c, void*& p, u32 z) { p = fn_0002b9a0(K(c->tag), c->n * z, 0); } static void ap2(const Cfg* c, void*& p, u32 z) { p = fn_0002b9a0(K(c->tag), c->n * z & ~15, 0); } int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext) { a = (Rec*)fn_0002b9a0(K(c->tag), c->n * 112 & ~15, 0); if (!a) return 0; } %s return 1; } bool initb(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext) { a = (Rec*)fn_0002b9a0(K(c->tag), c->n * 112 & ~15, 0); if (!a) return 0; } %s return 1; } };\n'%(o,o)
O=['tag = c->tag; ff = 0; cnt = (u32)c->n; w = c->w;','ff = 0; cnt = (u32)c->n; tag = c->tag; w = c->w;','cnt = (u32)c->n; tag = c->tag; ff = 0; w = c->w;']
O=[o.replace('(u32)c->n','(void*)(u32)c->n').replace('c->w','(u16*)c->w') for o in O]
X=['a_','b_','c_','d_','e_','g_']; SZ=[16,16,16,16,4,1]
fs=[];nms=[]
for h0,h1,ck,o,ib,f0 in itertools.product(('d','al','ap'),('al','ap','d'),(0,1,2),O,('init','initb'),(0,1)):
    def one(h,p,z): return {'d':'%s = fn_0002b9a0(K(c->tag), %s, 0);'%(p,'c->n * %d'%z if z>1 else 'c->n'),'al':'%s = al(c, %d);'%(p,z),'ap':'ap(c, %s, %d);'%(p,z)}[h]
    t0='if ('+' || '.join(X)+') return 0; '; t1='if (!Pb::%s(c)) return 0; '%ib
    al=' '.join(one(h0 if i==0 else h1,p,z) for i,(p,z) in enumerate(zip(X,SZ)))
    en={0:' if (!a_ || !b_ || !c_ || !d_ || !e_ || !g_) { destroy(); return 0; } return 1;',1:' if (a_ && b_ && c_ && d_ && e_ && g_) return 1; destroy(); return 0;',2:' if (!a_ || !b_ || !c_ || !d_ || !e_ || !g_) { this->destroy(); return 0; } else return 1;'}[ck]
    st=KS+base(o)+'struct P : Pb { void *a_, *b_, *c_, *d_, *e_, *g_; int in(const Cfg* c) { %s } };\nextern "C" int @(P* p, const Cfg* c) { return p->in(c); }\n'%((t0+t1 if f0==0 else t1+t0)+al+en)
    fs.append(W+st); nms.append((h0,h1,ck,O.index(o),ib,f0))
if __name__=='__main__':
  r=go('00bde430',fs,D=60,th=2,out=S+'/h_00bde430.cpp'); print(nms[r[1]])
  if r[0]==0: open(S+'/q3/sg_00bde430.cpp','w').write('// Pool with six parallel arrays: allocates everything or cleans up.\n'+r[3])
