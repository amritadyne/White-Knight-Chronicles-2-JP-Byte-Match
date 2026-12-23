import o4s; from o4s import *
OS_=dict(C); C.clear()
s=open(S+'/hkok/00c8f7b8.cpp').read()
C['00c8f3e8']=[(str(k),re.sub(r'(T::~T\(\) \{.*?)( ?\})\n// as',lambda m:'extern void (*G)(T*);\n'+m.group(1)+(' G(this);' if k==0 else ' (*G)(this);')+m.group(2)+'\n// as',s,flags=re.S).replace('00c8f7b8','00c8f3e8')) for k in (0,)]
for a,k1 in (('00ef6640',2),('00ef67e8',1)):
  C[a]=[(l,s.replace('int q; int y[%d];'%(25-k1),'int q; int y[%d];'%(27-k1-(k1==2)*0)).replace('int w[%d]; Hk<E*> b;'%(6 if k1==2 else 3),'int w[%d]; Hk<E*> b;'%(6 if k1==2 else 3))) for l,s in OS_[a]]
for a in ('00ca17d8','00ca1970'):
  C[a]=[(l+k,s.replace('int len = n * 2;','int len = n * 2; int rem = len % 512;').replace('len % 512;','rem;',2).replace('int rem = rem;','int rem = len % 512;')) for l,s in OS_[a] for k in 'x']
  C[a]=[(l,s.replace('int k = len > 511 ? 512 : rem;','int k; int h; if (len > 511) { k = 512; h = 256; } else { k = rem; h = rem / 2; }').replace('int h = k / 2; ','').replace('i < k / 2','i < h')) for l,s in C[a][:4]]+C[a]
C['00c99a18']=[(l+k,s.replace('struct A { N** d; int n; int cap; N* s[128]; A() : d(s), n(0), cap(0x80000080) {}','struct B { N** d; int n; int cap; B(N** a, int b, int c) : d(a), n(b), cap(c) {}').replace(', 24); } };',', 24); } };\nstruct A : B { N* s[128]; A() : B(s, 0, 0x80000080) {} };').replace('A a; ',x).replace('a.push' if k=='q' else 'zz','b.push')) for l,s in OS_['00c99a18'] for k,x in (('p','A a; '),('q','A a; B& b = a; '))]
C['00d81f48']=[(l+k,s.replace('int m = e.c ? 160 : e.b ? 208 : 256;',m)) for l,s in OS_['00d81f48'][2:] for k,m in (('a','int m = e.b ? (e.c ? 160 : 208) : (e.c ? 160 : 256);'),('b','int m = 256; if (e.b) m = 208; if (e.c) m = 160;'),('c','int m; if (e.c) m = 160; else if (e.b) m = 208; else m = 256;'),('d','int m = 256; if (e.c) m = 160; else if (e.b) m = 208;'))]
C['00d81f48']+=[(l+'i',s.replace('int r = e.v[j]->go(q, 256);','int r = e.v[j]->go(q, 256); if (e.bad(r)) return -1; }').replace('int y[8]; };','int y[8]; bool bad(int r) const { int m = 256; if (b) m = 208; if (c) m = 160; return r < 0 || m < r; } };').split('return -1; } int m')[0]+'return -1; } } return 224; }\n// as .fn_00d81f48 00d81f48\n') for l,s in OS_['00d81f48'][2:]]
for a in ('00d87470','00d86e08'):
  C[a]=[(l,s.replace('0.01f','0.0f')) for l,s in OS_[a]]
C['00b60308']=[(l,s.replace(vt(7,'Y* y()'),vt(7,'Y* y()').replace('void v','void w'))) for l,s in OS_['00b60308']]
C['00cc41f8']=[(l+k,s.replace(x,y)) for l,s in OS_['00cc41f8'] for k,x,y in (('a','p < e','e > p'),('b','p < e','p < e'))]
C['00cc41f8']+=[(l+'c',s.replace('u32 k = p[0]; if (k > 9) { fn_00cb92e4(s, k, k);','if (p[0] > 9) { fn_00cb92e4(s, p[0], p[0]);')) for l,s in C['00cc41f8']]
s=OS_['00b340c4'][0][1]
C['00b340c4']=[(k,s.replace(x,y)) for k,x,y in (('a','p = e.p; *o = t->w; *b = e.b; e.b = 0;','*o = t->w; p = e.p; *b = e.b; e.b = 0;'),('b','E& e = t->e[n]; *ix = n; p = e.p; *o = t->w; *b = e.b; e.b = 0;','p = t->get(n, o, b, ix);'),('c','E& e = t->e[n]; *ix = n; p = e.p; *o = t->w; *b = e.b; e.b = 0;','E* e = &t->e[n]; *ix = n; *o = t->w; void* q = e->p; *b = e->b; e->b = 0; p = q;'))]
C['00b340c4']=[(l,t.replace('int full; };','int full; void* get(int n, int* o, u8* b, int* ix) { E& x = e[n]; *ix = n; *o = w; *b = x.b; x.b = 0; return x.p; } };')) for l,t in C['00b340c4']]
C['00b340c4']+=[('d',C['00b340c4'][1][1].replace('*o = w; *b = x.b; x.b = 0; return x.p;','*o = w; void* q = x.p; *b = x.b; x.b = 0; return q;'))]
if __name__=='__main__':
  for a,it in C.items():
    if not it: print(a,'none'); continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,44)
    except Exception as e: print(a,'EXC',str(e)[:200])
