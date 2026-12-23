import p5j; from p5j import *
PJ=dict(C); C.clear()
s=PJ['00edf9c0'][0][1]
v=[('a',s),('b',s.replace('Hk<A*>* o)','Hk<A*>& o)').replace('o->push','o.push')),('c',s.replace('int lv,','long long lv,').replace('>= lv','>= (int)lv')),('d',s.replace('p.a->k >= lv','ck(p.a, lv)').replace('struct T { char z[16]','static inline bool ck(A* a, int l) { return a->k >= l; }\nstruct T { char z[16]')),('e',s.replace('int lv,','const int& lv_,').replace('Hk<Pr> l;','int lv = (int)&lv_; Hk<Pr> l;'))]
C['00edf9c0']=v+[('z'+l,t.replace('Hk<A*>* o)','Hk<A*>& o)').replace('o->push','o.push')) for l,t in v[2:]]
s=PI['00e7aee8'][1][1]
s=s.replace('char* c = b->d; char* e = c + b->n; while (c < e) {','char* c = b->d; char* e = (char*)b + (b->n + 16); do {').replace('(vf)vec_splat_s32(0)','(vf){0.0f, 0.0f, 0.0f, 0.0f}')
j=s.rindex('} } }'); s=s[:j]+'} while (c < e); } }'+s[j+5:]
C['00e7aee8']=[('a',s),('b',s.replace('Bk* b = (*t)[0]; int k = 1; for (;; b = (*t)[k++]) {','for (int k = 0;;) { Bk* b = (*t)[k++];')),('c',s.replace('for (;; b = (*t)[k++])','for (;; b = (*t)[k], k++)'))]
s=PJ['00ca9c70'][0][1].replace('R1::n = c.n; R1::m = c.n;','int k = c.n; R1::n = k; R1::m = k;')
C['00ca9c70']=[('a',s),('b',s.replace('fn_00cd8324(void*, int)','fn_00cd8324(void*, long long)'))]
s=PJ['00e29a98'][1][1].replace('p->n = n; p->m = n; p->sz = s;','char** d = p->d; p->m = n; p->n = n; p->sz = s;').replace('p->d[i]','d[i]').replace('p->d,','d,')
C['00e29a98']=[('a',s),('b',s.replace('r->w = w; r->c = 0;','r->c = 0; r->w = w;')),('c',s.replace('p->m = n; p->n = n;','p->n = n; p->m = n;')),('d',s.replace('r->w = w; r->c = 0;','r->c = 0; r->w = w;').replace('p->m = n; p->n = n;','p->n = n; p->m = n;'))]
if __name__=='__main__':
  for a,it in C.items():
    if not it: print(a,'none'); continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,60)
    except Exception as e: print(a,'EXC',str(e)[:200])
