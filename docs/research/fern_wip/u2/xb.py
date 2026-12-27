t=open(__import__('os').environ['S']+'/u2/w7.py').read(); exec(t[:t.index("T8='struct")])
s=open(S+'/keep/hj_00a93978.cpp').read().replace('fn_00bc97a0(const char*, const char*);','fn_00bc97a0(const char*, const char*) __attribute__((pure));'); H=s[s.index('\n')+1:s.index('void* f(')]
O=[]
for w in ('while (lo <= hi) {',):
 for c in ('int c = v ? fn_00bc97a0((char*)(q + b), n) : fn_00bc97a0("", n);','int c; if (v == 0) c = fn_00bc97a0("", n); else c = fn_00bc97a0((char*)(q + b), n);','int c = cmp(b, v, n);','s64 c = v ? fn_00bc97a0((char*)(q + b), n) : fn_00bc97a0("", n);','int c = fn_00bc97a0(at(b, v), n);','int c = fn_00bc97a0(at(b, v), n) ;'):
  for z in ('if (c > 0) hi = m - 1; else if (c < 0) lo = m + 1; else { *o = m; return x->m_16; }','if (c > 0) { hi = m - 1; } else { lo = m + 1; if (c >= 0) { *o = m; return x->m_16; } }','if (c > 0) hi = m - 1; if (c < 0) lo = m + 1; if (c == 0) { *o = m; return x->m_16; }','if (c < 0) lo = m + 1; else if (c > 0) hi = m - 1; else { *o = m; return x->m_16; }','if (c > 0) { hi = m - 1; continue; } if (c < 0) { lo = m + 1; continue; } *o = m; return x->m_16;'):
   O.append('u32 b = x->m_0; if (b == 0) return 0; int lo = 0; int hi = x->m_8 - 1; '+w+' int m = ((hi - lo) >> 1) + lo; u32 v = x->m_12[m]; '+('u32 q = le(v); ' if 'cmp' not in c and 'at(' not in c else '')+c+' '+z+' } int w = x->m_4; if (w >= 0 && *d < 0) *d = w; return 0;')
H=H.replace('return (char*)g_012043a0_;','return "";')+'typedef long long s64; static inline int cmp(u32 b, u32 v, const char* n) { u32 q = le(v); if (v == 0) return fn_00bc97a0("", n); return fn_00bc97a0((char*)(q + b), n); }\n'
E('00a93978','Ix* x, const char* n, int* o, int* d','P2IxPKcPiS3_',O,'void*')
