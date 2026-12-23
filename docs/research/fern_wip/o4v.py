import o4u; from o4u import *
OU=dict(C); C.clear()
for a in ('00ef6640','00ef67e8'):
  C[a]=[(l+k,s.replace('struct Pr { int c, d; X* x; int e; };\nstruct R { vf a, b; Pr p; };',r)) for l,s in OU[a] if l[1]=='a' for k,r in (('a','struct Pr { int c, d; X* x; int e; };\nstruct R { vf a, b; Pr p; R& operator=(const R& o) { a = o.a; b = o.b; p = o.p; return *this; } };'),('b','struct Pr { int c, d; X* x; int e; };\nstruct Vc { vf v; Vc& operator=(const Vc& o) { v = o.v; return *this; } };\nstruct R { Vc a, b; Pr p; };'))]
  C[a]+=[(l+'s',s.replace('void rm(int i) { n--; d[i] = d[n]; }','void rm(int i) { n--; if (n != i) d[i] = d[n]; }')) for l,s in C[a][:1]]
for a in ('00ca17d8','00ca1970'):
  C[a]=[(l+'s',s.replace('char b[512]; while','char b[512]; const char* s = p; while').replace('(b, p, k)','(b, s, k)').replace('p += k;','s += k;')) for l,s in OU[a] if l in('030','000','130','230')]+[(l+'t',s.replace('else t->s->go(p, n * 2);','else { t->s->go(p, n * 2); }').replace('int len = n * 2;','const char* s = p; int len = n * 2;').replace('(b, p, k)','(b, s, k)').replace('p += k;','s += k;')) for l,s in OU[a] if l in('030','000','130','230')]
def chk(body): return body
C['00d81f48']=[]
hd=OS_['00d81f48'][0][1].split('struct E')[0]
for i,m in enumerate(('int m = b == 0 ? (c ? 160 : 256) : (c ? 160 : 208);','int m = 256; if (b) m = 208; if (c) m = 160;','int m = c ? 160 : b ? 208 : 256;')):
  for j,(rt,no,ok,use) in enumerate((('bool','false','true','if (!e.chk(*q)) return -1;'),('int','-1','0','if (e.chk(*q) < 0) return -1;'),('int','1','0','if (e.chk(*q)) return -1;'))):
    C['00d81f48'].append((f'{i}{j}',hd.replace('go(Q*, int)','go(const Q&, int)')+f'struct E {{ int z[5]; V** v; int n; u8 b, c; int y[8]; {rt} chk(const Q& q) const {{ for (int j = 0; j < n; j++) {{ int r = v[j]->go(q, 256); {m} if (r < 0 || m < r) return {no}; }} return {ok}; }} }};\nstruct T {{ int z[48]; E* e; int n; }};\nextern "C" int fn_00d81f48(T* t, Q* q) {{ if (q->b == 0 && q->a != 0) return -1; for (int i = 0; i < t->n; i++) {{ E& e = t->e[i]; {use} }} return 224; }}\n// as .fn_00d81f48 00d81f48\n'))
for a in ('00d87470','00d86e08'):
  C[a]=[(l+'p',s.replace('T* t, Bx& m','T* t, Bx* m').replace('m.a','m->a').replace('m.b','m->b').replace(', m)',', *m)') if a[-1]=='8' else s) for l,s in OU[a] if l[1]=='f']
  C[a]+=[(l+'k',re.sub(r'stub_K\.v\[(\d)\]',r'K(\1)',s).replace('extern K4 stub_K;','extern K4 stub_K;\nstatic inline const vf& K(int i) { return stub_K.v[i]; }')) for l,s in C[a]]
for l,s in OU['00cc41f8'][:4]:
  C.setdefault('00cc41f8',[]).extend([(l+'1',s.replace('u32* b, u32* e, void* s','u32* b, u32* e, S* s').replace('extern "C" void fn_00cb','struct S;\nextern "C" void fn_00cb')),(l+'2',s.replace('u32* b, u32* e, void* s','u32* b, u32* e, S& s').replace('extern "C" void fn_00cb','struct S;\nextern "C" void fn_00cb').replace('(s, ','(&s, ')),(l+'3',s.replace('u32* b, u32* e, void* s','U* b, U* e, S& s').replace('extern "C" void fn_00cb','struct S;\nstruct U { const char* s; };\nextern "C" void fn_00cb').replace('(s, ','(&s, ').replace('u32* p','U* p').replace('u32 k = p[0];','u32 k = (u32)p->s;').replace('p[0]','(u32)p->s').replace('p[3]','(u32)p[3].s').replace('*(char*)(u32)p->s','*p->s'))])
OV_=dict(C)
if __name__=='__main__':
  for a,it in C.items():
    if not it: print(a,'none'); continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,3,44)
    except Exception as e: print(a,'EXC',str(e)[:200])
