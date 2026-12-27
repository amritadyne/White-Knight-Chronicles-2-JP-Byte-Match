from qu1 import *
import qu1
base={k:v[0] for k,v in o.items()}; base.update(C=o['C'][36],D=o['D'][3],E=o['E'][1])
o['w8']=['u32 w80;','int w80;','void* w80;']; o['w4']=['u32 w84;','int w84;','void* w84;']
o['bt']=['u64 a, b;','s64 a, b;']; o['ot']=['u64 a112, a120, a128;','s64 a112, a120, a128;']
o['sn']=['static inline void sn(Nm* n, const char* s) { n->s = s; n->h = fn_00aceee0(s); }','static inline Nm& sn(Nm* n, const char* s) { n->s = s; n->h = fn_00aceee0(n->s); return *n; }','static inline void sn(Nm* n, const char* s) { Nm x; n->s = s; x.h = fn_00aceee0(s); n->h = x.h; }']
o['ab']=['','p']
E2=[]
for x in o['E']:
    E2.append(x); 
    if '@c->a112 = b->a; @c->a128 = b->b;' in x: E2.append(x.replace('@c->a112 = b->a; @c->a128 = b->b;','{ s64 l = b->b; @c->a112 = b->a; @c->a128 = l; }')); E2.append(x.replace('@c->a112 = b->a; @c->a128 = b->b;','{ s64 l = b->a, m = b->b; @c->a112 = l; @c->a128 = m; }'))
    if '@c->w84 = x; @c->w80 = bad;' in x: E2.append(x.replace('@c->w84 = x; @c->w80 = bad;','set8(@c, bad, x);'))
o['E']=E2
for k in o: base.setdefault(k,o[k][0])
_g=qu1.g
def g(c):
    x=_g(c).replace('u32 w80, w84, z88[2];',c['w8']+' '+c['w4']+' u32 z88[2];').replace('u64 a, b;',c['bt'],1).replace('u64 a112, a120, a128;',c['ot'],1).replace(o['sn'][0],c['sn'],1)
    return x.replace('Op* f(T* t','static inline void set8(Op* o, u32 a, u32 b) { *(u32*)&o->w80 = a; *(u32*)&o->w84 = b; }\nOp* f(T* t').replace('->w80 = bad','->w80 = %sbad'%('(void*)' if 'void' in c['w8'] else '')).replace('->w84 = x','->w84 = %sx'%('(void*)' if 'void' in c['w4'] else ''))
rand('00ad30cc',o,g,float(sys.argv[1]),['E','w8','w4','bt','ot','sn','c','T','b'],base,seed=int(sys.argv[2]))
