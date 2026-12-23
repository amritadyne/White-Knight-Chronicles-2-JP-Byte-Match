import o4t; from o4t import *
OT=dict(C); C.clear()
for a in ('00ef6640','00ef67e8'):
  C[a]=[(l+k,s.replace('struct R { vf a, b; int c, d; X* x; int e; };',r).replace('[i].x','[i].p.x').replace('r.x->','r.p.x->')) for l,s in OT[a] for k,r in (('a','struct Pr { int c, d; X* x; int e; };\nstruct R { vf a, b; Pr p; };'),('b','struct Pr { int c, d; X* x; int e; Pr& operator=(const Pr& o) { c = o.c; d = o.d; x = o.x; e = o.e; return *this; } };\nstruct R { vf a, b; Pr p; };'),('c','struct P2 { int c, d; X* x; int e; };\nunion Pr { struct { int c, d; X* x; int e; }; P2 v; };\nstruct R { vf a, b; Pr p; R& operator=(const R& o) { a = o.a; b = o.b; p.v = o.p.v; return *this; } };'))]
for a in ('00ca17d8','00ca1970'):
  hd=OS_[a][0][1].split('if (t->f)')[0]
  C[a]=[(str(i)+str(j)+str(m),hd+f'if (t->f) {{ int len = n * 2; {d} while (len > 0) {{ {c} fn_00c86d2c(b, p, k); {q} t->s->go(b, k); len -= k; p += k; }} }} else t->s->go(p, n * 2); }}\n// as .fn_{a} {a}\n') for i,(d,c) in enumerate((('int rem = len % 512; int hr = rem / 2; int k = 512, h = 256; char b[512];','if (len < 512) { k = rem; h = hr; }'),('int k = 512, h = 256; char b[512];','if (len < 512) { k = n * 2 % 512; h = k / 2; }'),('int k = 512, h = 256; int rem = len % 512; char b[512];','if (len < 512) { k = rem; h = rem / 2; }'))) for j,q in enumerate(('char* q = b; for (int i = 0; i < h; i++) { char x = q[0]; char y = q[1]; q[0] = y; q[1] = x; q += 2; }','char* q = b; for (int i = 0; i < h; i++) { char x = q[0]; q[0] = q[1]; q[1] = x; q += 2; }','char* q = b; for (int i = 0; i < h; i++) { char* r = q++; char x = *r; char* s = q++; char y = *s; *r = y; *s = x; }','char* q = b; char* r = b + 1; for (int i = 0; i < h; i++) { char x = *q; char y = *r; *q = y; *r = x; q = r + 1; r += 2; }')) for m in (0,)]
C['00c99a18']=[(l,re.sub(r'(struct B \{.*?)~A\(\)',r'\1~B()',s,flags=re.S)) for l,s in OT['00c99a18']]
C['00d81f48']=[(l+k,s.split('int m = ')[0]+'int m = '+m+s[s.index(' if (r < 0'):]) for l,s in OT['00d81f48'] if 'a' in l for k,m in (('x','e.b == 0 ? (e.c ? 160 : 256) : (e.c ? 160 : 208);'),('y','256; if (!e.b) { if (e.c) m = 160; } else if (e.c) m = 160; else m = 208;'),('z','e.c ? 160 : 256; if (e.b) m = e.c ? 160 : 208;'))]
C['00d81f48']+=[(l+'w',s.replace('if (!q->b) { if (q->a) return -1; }','if (q->b == 0 && q->a != 0) return -1;')) for l,s in C['00d81f48']]
for a in ('00d87470','00d86e08'):
  C[a]=[]
  for l,s in OT[a]:
    C[a].append((l+'f',s.replace('extern int stub_I[];','struct I3 { int z[16]; };\nextern I3 stub_I;\nstatic inline const I3& id() { return stub_I; }').replace('go(int*, float, Bx*)','go(const I3&, float, Bx&)').replace('go(stub_I,','go(id(),').replace(', &m)',', m)').replace(', &o)',', o)').replace('T* t, Bx* m','T* t, Bx& m').replace('m->','m.')))
    C[a].append((l+'g',s.replace('extern int stub_I[];','struct I3 { int z[16]; };\nextern I3 stub_I;').replace('go(int*, float, Bx*)','go(const I3&, float, Bx&)').replace(', &m)',', m)').replace(', &o)',', o)').replace('T* t, Bx* m','T* t, Bx& m').replace('m->','m.')))
C['00cc41f8']=[(l+k,s.replace('u32* p, u32* e, void* s','u32* b, u32* e, '+st).replace('for (;','for (u32* p = b;')) for l,s in OS_['00cc41f8'] for k,st in (('a','void* s'),)]
C['00cc41f8']+=[(l+'c',s.replace('u32 k = p[0]; if (k > 9) { fn_00cb92e4(s, k, k);','if (p[0] > 9) { fn_00cb92e4(s, p[0], p[0]);')) for l,s in C['00cc41f8']]
if __name__=='__main__':
  for a,it in C.items():
    if not it: print(a,'none'); continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,44)
    except Exception as e: print(a,'EXC',str(e)[:200])
