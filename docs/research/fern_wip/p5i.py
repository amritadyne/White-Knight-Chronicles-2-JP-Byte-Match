import p5h; from p5h import *
PH=dict(C); C.clear()
s=PH['00e418e8'][0][1]
C['00e418e8']=[(k,x) for k,x in (('a',s.replace('u32 fl; };','u32 f0 : 12, f1 : 2, f2 : 18; };').replace('t->q->fl = (t->q->fl & 0xfff) | 0x40000;','t->q->f1 = 1;').replace('q->s = t->l.n; t->l.push(q);','Hk<Q*>& l = t->l; q->s = l.n; l.push(q);')),)]
C['00e418e8'].append(('b',C['00e418e8'][0][1].replace('Hk<Q*>& l = t->l; q->s = l.n; l.push(q);','ad(t->l, q);').replace('struct T {','static inline void ad(Hk<Q*>& l, Q* q) { q->s = l.n; l.push(q); }\nstruct T {')))
def x82(s): return s.replace('O** fn_00c8f588(u32, int, int); ','').replace('p = fn_00c8f588','p = (O**)fn_00c8f588')
for a in ('00d82aa8','00d83850'): C[a]=[(l,x82(s)) for l,s in PH[a]]
s=PH['00e7aee8'][0][1]
s=s.replace('(Bk*** t, char** x, void* a)','(Bk*** t, char** x)').replace(', a);',', x);')
C['00e7aee8']=[('a',s),('b',s.replace('int k = 0; for (;;) { Bk* b = (*t)[k++];','Bk* b = (*t)[0]; int k = 1; for (;; b = (*t)[k++]) {')),('c',s.replace('int k = 0; for (;;) { Bk* b = (*t)[k++];','Bk* b = (*t)[0]; int k = 1; for (;; b = (*t)[k], k++) {').replace('case 4: case 5: case 12: case 13:','case 2: case 3: case 6: case 10: case 11: case 14: case 4: case 5: case 12: case 13:') )][:2]
C['00edf9c0']=[(l,s.replace('* 5)','').replace('+ 232) == 5)','+ 232) != 5)')) for l,s in PH['00edf9c0']]
C['00edf9c0']+=[(l+'k',s.replace('if (p.a->k >= lv) {','if (p.a->k < lv) continue; {')) for l,s in C['00edf9c0']]
s=PH['00e0bed8'][0][1]
C['00e0bed8']=[(l+k,s.replace('t->v.push(o);',r)) for l,s in PH['00e0bed8'] for k,r in (('x','T* u = t; u->v.push(o);'),('y','ad(t->v, o);'))]
C['00e0bed8']=[(l,s.replace('extern "C" { void fn_00c91ca4(void*); void fn_00e425a4','static inline void ad(Hk<O*>& l, O* q) { l.push(q); }\nextern "C" { void fn_00c91ca4(void*); void fn_00e425a4')) for l,s in C['00e0bed8']]
s=PH['00ca9c70'][0][1]
C['00ca9c70']=[('a',s),('b',s.replace('q[i] = new Y(c.sz);','{ int z = c.sz; q[i] = new Y(z); }')),('c',s.replace('ND* al(int k, int s) { FL& g = f[k]; ND* r = g.h; if (r) { g.n--; g.h = r->nx; return r; } return','ND* al(int k, int s) { FL* g = &f[k]; ND* r = g->h; if (r) { g->n--; g->h = r->nx; return r; } return')),('d',s.replace('ND* al(int k, int s) { FL& g = f[k]; ND* r = g.h; if (r) { g.n--; g.h = r->nx; return r; } return fn_00c8e418(this, k, s); }','ND* al(int k, int s) { FL& g = f[k]; ND* r = g.h; if (r) { g.n--; g.h = r->nx; } else r = fn_00c8e418(this, k, s); return r; }'))]
s=PH['00e29a98'][0][1]
C['00e29a98']=[('a',s.replace('int k = w * 16; P* p','P* p').replace('int s = k + 32;','int k = w * 16; int s = k + 32;')),('b',s.replace('int k = w * 16; P* p','P* p').replace('int s = k + 32;','int s = w * 16 + 32;').replace(', k);',', w * 16);'))]
if __name__=='__main__':
  for a,it in C.items():
    if not it: print(a,'none'); continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,75)
    except Exception as e: print(a,'EXC',str(e)[:200])
