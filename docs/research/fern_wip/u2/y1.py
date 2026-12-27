exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
import itertools
S9='struct Sn { char z[60]; char m_60[304]; s8 m_364[16]; }; extern "C" { Sn* fn_00a9c84c(int, const char*); void fn_00aa6e64(void*, int, int); }\n'
H=DL+S9
e=EE('sgxsnd.c',1911,'out of bus index (%d)','b')
A='Sn* s = fn_00a9c84c(id, "SetBusLevel"); if (!s) return; '
O=[]
for g in ('if ((u32)b > 3) { %s return; } '%e,'switch (b) { case 0: case 1: case 2: case 3: break; default: %s return; } '%e,'if (b < 0 || b > 3) { %s return; } '%e):
 for q in ('int q = 0; if (v > -1) { q = v; if (v > 4096) q = 4096; } fn_00aa6e64(s->m_60, b + 20, q);','int q = v; if (v <= -1) q = 0; else if (v > 4096) q = 4096; fn_00aa6e64(s->m_60, b + 20, q);','int q = v < 0 ? 0 : v > 4096 ? 4096 : v; fn_00aa6e64(s->m_60, b + 20, q);','if (v > 4096) { fn_00aa6e64(s->m_60, b + 20, 4096); return; } int q = 0; if (v > -1) q = v; fn_00aa6e64(s->m_60, b + 20, q);','int q = 0; if (v > -1) { if (v > 4096) { fn_00aa6e64(s->m_60, b + 20, 4096); return; } q = v; } fn_00aa6e64(s->m_60, b + 20, q);','fn_00aa6e64(s->m_60, b + 20, v < 0 ? 0 : (v > 4096 ? 4096 : v));','int q; if (v < 0) q = 0; else { if (v > 4096) q = 4096; else q = v; } fn_00aa6e64(s->m_60, b + 20, q);'):
  O.append(A+g+q)
G('00aa1344','int id, int b, int v','iii',O)
for a,nm,lim,c1,ex,off in (('00aa2440','SetFilterGain','4.0f','16384','v * 4096.0f','34'),('00aa254c','SetFilterFc','24000.0f','24000','v','26')):
 e=EE('sgxsnd.c',1996,'out of filter index (%d)','i')
 O=[]
 for g in ('if ((u32)i > 3) { %s return; } '%e,'switch (i) { case 0: case 1: case 2: case 3: break; default: %s return; } '%e):
  for q in ('int q; if (v < L) { if (v < 0.0f) q = 0; else q = (int)(X); } else q = C; K(q);','int q = C; if (v < L) { q = 0; if (!(v < 0.0f)) q = (int)(X); } K(q);','int q = C; if (v < L) { if (v < 0.0f) q = 0; else { K((int)(X)); return; } } K(q);','int q = C; if (v < L) { q = 0; if (!(v < 0.0f)) { q = (int)(X); K(q); return; } } K(q);','int q; if (!(v < L)) q = C; else if (v < 0.0f) q = 0; else q = (int)(X); K(q);','float w = L; if (v < w) { w = 0.0f; if (!(v < w)) w = v; } K((int)(X));'.replace('X','X') ):
   O.append('Sn* s = fn_00a9c84c(id, "%s"); if (!s) return; '%nm+g+q.replace('X',ex if 'float w' not in q else ex.replace('v','w')).replace('L',lim).replace('C',c1).replace('K(','fn_00aa6e64(s->m_60, i + %s, '%off))
 G(a,'int id, int i, float v','iif',O)
H=DL+stub('int','stub_00aa150c','int, int, int, int, int, const char*')+'extern "C" { int fn_00a94ce8(int, const char*, int*, int*, int*); int fn_00a95e00(const char*, int*, int*, int*, int*); }\n'
e=EE('sgxsnd.c',1183,'unknown name (%s)\\n','n')
O=[]
for c in ('if (id >= 0) r = fn_00a94ce8(id, n, &a, &b, &c); else r = fn_00a95e00(n, &id, &a, &b, &c);','if (id < 0) r = fn_00a95e00(n, &id, &a, &b, &c); else r = fn_00a94ce8(id, n, &a, &b, &c);','r = id >= 0 ? fn_00a94ce8(id, n, &a, &b, &c) : fn_00a95e00(n, &id, &a, &b, &c);'):
 for d in ('if (r) return stub_00aa150c(a, id, b, c, v, n); %s return -2;'%e,'if (!r) { %s return -2; } return stub_00aa150c(a, id, b, c, v, n);'%e,'int k; if (r) k = stub_00aa150c(a, id, b, c, v, n); else { %s k = -2; } return k;'%e):
  O.append('int a, b, c, r; '+c+' '+d)
O+=[o.replace('int a, b, c, r; ','int a, b, c; bool r; ') for o in O]
G('00aa1e24','int id, const char* n, int v','iPKci',O,'int')
H='typedef long long s64; '+'extern "C" { void fn_00a92520(); void fn_00a91634(); }\n'
O=[]
for x in ('s64 v = p[0] | ((s64)p[2] << 32) | (p[1] << 16);','s64 v = ((s64)p[2] << 32) | p[0] | (p[1] << 16);','s64 v = p[0]; v |= (s64)p[2] << 32; v |= p[1] << 16;','s64 v = p[0] | (p[1] << 16) | ((s64)p[2] << 32);','s64 v = p[0]; v |= p[1] << 16; v |= (s64)p[2] << 32;'):
 for o in ('v |= 1LL << n;','v = v | (1LL << n);'):
  for st in ('p[0] = v; p[1] = v >> 16; p[2] = v >> 32;','p[2] = v >> 32; p[1] = v >> 16; p[0] = v;'):
   for g in ('if ((u32)(n - 6) > 31) return; fn_00a92520(); %s %s %s fn_00a91634();','if (n >= 6 && n <= 37) { fn_00a92520(); %s %s %s fn_00a91634(); }'):
    O.append(g%(x,o,st))
    O.append(g%(x.replace(';',' | (1LL << n);'),'',st))
G('00aa6dcc','u16* p, int n','Pti',O)
