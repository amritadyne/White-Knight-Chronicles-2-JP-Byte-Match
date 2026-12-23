import p5b; from p5b import *
PB=dict(C); C.clear()
s=PB['00b34268'][3][1]
i=s.index('*ix = k; E& e'); j=s.index('g.b = 0; }')+9
C['00b34268']=[(str(k),s[:i]+x+s[j:]) for k,x in enumerate(('*ix = k; int w = t->w; void* q = t->e[k].p; E& g = t->e[t->tl]; *o = w; p = q; g.b = 0;','*ix = k; E* d = t->e; E& e = d[k]; E& g = d[t->tl]; *o = t->w; p = e.p; g.b = 0;','E& e = t->e[k]; *ix = k; E& g = t->e[t->tl]; *o = t->w; p = e.p; g.b = 0;','*ix = k; E& g = t->e[t->tl]; E& e = t->e[k]; *o = t->w; p = e.p; g.b = 0;','*ix = k; int m = t->tl; E& e = t->e[k]; E& g = t->e[m]; *o = t->w; p = e.p; g.b = 0;','*ix = k; p = t->gt(k, o);'))]
C['00b34268']=[(l,t.replace('u32 full; };','u32 full; void* gt(int k, int* o) { E& e = this->e[k]; E& g = this->e[tl]; *o = w; void* q = e.p; g.b = 0; return q; } };')) for l,t in C['00b34268']]
s=PB['00d16af8'][0][1]; lp='for (int j = 0; j < e.n; j++) e.b[j].q = fn_00c87a30(e.b[j].q);'
C['00d16af8']=[(str(k),s.replace('s[i].b',sb).replace(lp,x)) for sb in ('(s + i)->b','(&s[i])->b','i[s].b') for k,x in enumerate((lp,'int j = 0; while (j < e.n) { e.b[j].q = fn_00c87a30(e.b[j].q); j++; }','int j = 0; if (e.n > 0) do { e.b[j].q = fn_00c87a30(e.b[j].q); } while (e.n > ++j);','for (int j = 0; j < r[i].n; j++) r[i].b[j].q = fn_00c87a30(r[i].b[j].q);','for (int j = 0; j < e.n; ++j) { char*& q = e.b[j].q; q = fn_00c87a30(q); }','for (int j = 1; j <= e.n; j++) e.b[j - 1].q = fn_00c87a30(e.b[j - 1].q);'))]
C['00d81128']=[(l+k,s.replace('Ct& c = t->c;',x).replace('c.first','c->first').replace('c.next','c->next').replace('c.get','c->get').replace('0.0f; for',z+'; for')) for l,s in PB['00d81128'][:1] for z in ('0.0f','-1.0f') for k,x in (('a','Ct* c = (Ct*)((int*)t + 4);'),('b','Ct* c = t->gc();'))]
C['00d81128']=[(l,s.replace('int z[4]; Ct c; };','int z[4]; Ct c; Ct* gc() { return &c; } };')) for l,s in C['00d81128']]
if __name__=='__main__':
  for a,it in C.items():
    if not it: print(a,'none'); continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,44)
    except Exception as e: print(a,'EXC',str(e)[:200])
