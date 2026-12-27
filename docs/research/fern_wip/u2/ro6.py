import tryd,os; S=os.environ['S']
s=open('/home/user/land/src/game/o3_00aed410.cpp').read().replace('_00aed410','').replace('extern "C" void stub_any();\n','')
i=s.index('struct T {'); H=s[:i]
V=[]
D='''struct Mm; extern "C" int fn_00af4fd4(void* g, Mm* m, void* o) %s; extern void* g_01550c04_;
struct T { int z[25]; int k; Pn<Kt<36> > a; void ini() { k = 0; a.rs(65536); } int add(void* g, Mm* m) { int n = fn_00af4fd4(g, m, &a[k]); k += n; return n; } };
struct Ls { int z; Mm** v; };
'''
for th in ('','throw()'):
 for g in ('void* g = g_01550c04_; ','char* g = *(char**)&g_01550c04_; '):
  for lp in ('for (int i = 0; i < n; i++) { for (Mm** m = v[i]->v; *m; m++) CALL }','for (int i = 0; i < n; i++) { Mm** m = v[i]->v; while (*m) { CALL m++; } }','for (int i = 0; i != n; i++, v++) { for (Mm** m = (*v)->v; *m; m++) CALL }'):
   for call in ('t->k += fn_00af4fd4(g, *m, &t->a[t->k]);','{ int e = fn_00af4fd4(g, *m, &t->a[t->k]); t->k += e; }','{ int k = t->k; t->k += fn_00af4fd4(g, *m, &t->a.p[k]); }','{ int k = t->k; k = fn_00af4fd4(g, *m, &t->a.p[k]) + t->k; t->k = k; }','t->add(g, *m);'):
    for nt in ('int',):
     V.append(H+D%th+'void f(T* t, Ls** v, %s n) { t->ini(); %s%s }\n// as ._Z1fP1TPP2Lsi 00aed2ac\n'%(nt,g,lp.replace('CALL',call)))
r=tryd.score('00aed2ac',V,['-O3']); print([x[0] for x in r]); m=min(range(len(V)),key=lambda i:r[i][0]); print('; '.join(r[m][1])[:900]); print(V[m][-420:]); open(S+'/u2/last_00aed2ac.cpp','w').write(V[m])
if r[m][0]==0: open(S+'/gm/o3_00aed2ac.cpp','w').write(V[m])
