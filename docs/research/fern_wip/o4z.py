import o4y; from o4y import *
OY=dict(C); C.clear()
for a in ('00ef6640','00ef67e8'):
  s=o4v.OV_[a][0][1]
  s=s.replace('R& operator=(const R& o) { a = o.a; b = o.b; p = o.p; return *this; } };','};')
  C[a]=[(k,s.replace('void rm(int i) { n--; d[i] = d[n]; }',r)) for k,r in (('a','void rm(int i) { n--; T t = d[n]; d[i] = t; }'),('b','void rm(int i) { T t = d[--n]; d[i] = t; }'))]
  C[a]+=[(l+'c',t.replace('vf a, b; Pr p; };','vf a, b; Pr p; R(const R& o) : a(o.a), b(o.b), p(o.p) {} R& operator=(const R& o) { a = o.a; b = o.b; p = o.p; return *this; } };')) for l,t in C[a]]
  C[a]+=[(l+'d',t.replace('struct Pr { int c, d; X* x; int e; };\nstruct R { vf a, b; Pr p;','struct Px { X* x; };\nstruct R { vf a, b; int c, d; Px p; int e;')) for l,t in C[a]]
C['00fce0c8']=[(l,s.replace('(t->m + 1) * 2',r)) for l,s in OY['00fce0c8'][:2] for r in ('t->m + (t->m + 2)','t->m + t->m + 2')]+[('z',OY['00fce0c8'][0][1].replace('stub_00fcdf68(t, (t->m + 1) * 2)','{ int c = t->m + 1; stub_00fcdf68(t, c + c); }')),('y',OY['00fce0c8'][0][1].replace('int i = a & t->m;','int m = t->m; int i = a & m;'))]
C['00f9e138']=OY['00f9e138'][1:2]
pre=o4x.pre+o4x.CN%('0','(*t)[i + 1] != (*t)[i]','+ 1')
C['00f9df88']=[(str(i)+l0[:3],pre+f'extern "C" int fn_00f9df88(Hk<float>* k, int n) {{ int c = cnt(k, n); int j = n + c; k->rs(j + 1); {b} return c - 2; }}\n// as .fn_00f9df88 00f9df88\n') for l0 in ('x',) for i,b in enumerate((
 'for (int i = n; i > 0;) { int q = i - 1; if ((*k)[q] != (*k)[i]) { (*k)[j] = (*k)[i]; j--; } (*k)[j] = (*k)[i]; j--; i = q; }',
 'int i = n; int q = n - 1; while (i > 0) { if ((*k)[q] != (*k)[i]) { (*k)[j] = (*k)[i]; j--; } (*k)[j] = (*k)[i]; j--; i = q; q--; }',
 'for (int i = n, q = n - 1; i > 0; i = q, q--) { if ((*k)[q] != (*k)[i]) { (*k)[j--] = (*k)[i]; } (*k)[j--] = (*k)[i]; }',
 'for (int i = n; i > 0; i--) { float a = (*k)[i - 1]; float b = (*k)[i]; if (a != b) { (*k)[j] = b; j--; } (*k)[j] = (*k)[i]; j--; }',
 'for (int i = 0; i < n; i++) { int q = n - i; if ((*k)[q - 1] != (*k)[q]) { (*k)[j] = (*k)[q]; j--; } (*k)[j] = (*k)[q]; j--; }',
 'for (int i = 0; i < n; i++) { if ((*k)[n - i - 1] != (*k)[n - i]) { (*k)[j] = (*k)[n - i]; j--; } (*k)[j] = (*k)[n - i]; j--; }'))]
if __name__=='__main__':
  for a,it in C.items():
    if not it: print(a,'none'); continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,3,60)
    except Exception as e: print(a,'EXC',str(e)[:200])
