exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
V1=open(S+'/u2/v1.py').read(); i=V1.index("# 1fd0/1d34"); j=V1.index("E('00ab1fd0'"); exec(V1[i:j]); H=H.replace(re.search(r'static inline void zr\(u64\* p\) \{[^}]*\}',H).group(0),'@Z').replace(', char*)',', void*)',9); H0=H
Zs=['static inline void zr(u64* p) { '+' '.join('p[%d] = 0;'%i for i in z)+' }' for z in itertools.permutations(range(5))]
def ez(a,b): go(a,[H0.replace('@Z',z)+'int f(void* p, char* o) { '+b+' }\n// as ._Z1fPvPc %s\n'%a for z in Zs])
PZ='t.m_36 = 1; t.m_12 = o; t.m_16 = b; t.m_37 = 0;'
A0='int h, a; Rq t; char b[512]; char* c = b; __builtin_strcpy(b, ""); char k[544]; int r = stub_00ab18e4(p, &a, &h, c); '
ez('00ab1fd0',A0+'if (r < 0) return r; if (stub_00ab1c5c(c, k) >= 0) return -201; Rq* q = &t; zr((u64*)q); '+PZ+' return fn_00ab0ecc(h, a, 1, 10, q);')
Zs=[z for z in Zs if '{ p[4]' in z][:12]
for z in Zs[:0]: pass
for b in ('if (r < 0) return r; if (stub_00ab1c5c(c, k) == -2) return -2; Rq* q = &t; zr((u64*)q); '+PZ+' int op; int fl = *(int*)(k + 528); if (fl & 1) op = 11; else if (fl & 2) op = 13; else return -1; return fn_00ab0ecc(h, a, 1, op, q);',
  'if (r >= 0) { r = -2; if (stub_00ab1c5c(c, k) != -2) { Rq* q = &t; zr((u64*)q); '+PZ+' int op; int fl = *(int*)(k + 528); r = -1; if (fl & 1) r = fn_00ab0ecc(h, a, 1, 11, q); else if (fl & 2) r = fn_00ab0ecc(h, a, 1, 13, q); } } return r;',
  'if (r < 0) return r; if (stub_00ab1c5c(c, k) == -2) return -2; int fl = *(int*)(k + 528); Rq* q = &t; zr((u64*)q); '+PZ+' if (fl & 1) return fn_00ab0ecc(h, a, 1, 11, q); if (fl & 2) return fn_00ab0ecc(h, a, 1, 13, q); return -1;'):
  ez('00ab1d34',A0+b)
