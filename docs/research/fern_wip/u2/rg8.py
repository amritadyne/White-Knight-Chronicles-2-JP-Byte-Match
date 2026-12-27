s0=open(__import__('os').environ['S']+'/u2/rg6.py').read(); exec(s0[:s0.index("V=[]; W=[]")])
E='fn_00bcdc80("global SharedBuffer object!!! "); TW '.replace('TW',TW)
BS=['if (!fn_00b31d50(s->m_44)) { '+E+'fn_00b3227c(s); } else fn_00b3227c(s); ','if (fn_00b31d50(s->m_44)) { fn_00b3227c(s); } else { '+E+'fn_00b3227c(s); } ','if (fn_00b31d50(s->m_44) == 0) { '+E+'} if (s) fn_00b3227c(s); ','int k = fn_00b31d50(s->m_44); if (!k) { '+E+'} fn_00b3227c(s); ','Sb& r = *s; if (!fn_00b31d50(r.m_44)) { '+E+'} fn_00b3227c(&r); ','sx(s); ']
V=[];W=[]
hh=h+'static inline void sx(Sb* s) { if (!fn_00b31d50(s->m_44)) { '+E+'} fn_00b3227c(s); }\nstatic inline void rl(Sb* s) { '
for b in BS:
 for m in ('u64* m = g_01550498_.m; fn_0105af08(m, 0); BB fn_0105af28(m);','fn_0105af08(g_01550498_.m, 0); BB fn_0105af28(g_01550498_.m);'):
  q=hh+'fn_0105af08(g_01550498_.m, 0); BB fn_0105af28(g_01550498_.m); }\n'.replace('BB',b if 'sx' not in b else BS[0])
  V.append(q+'void f(Sb* s) { '+m.replace('BB',b)+' }\n// as ._Z1fP2Sb 00b2f3c0\n')
  W.append(q+'void f(Sb* s) { fn_0105b108(g_01550498_.rw); int n = --s->m_16; fn_0105b068(g_01550498_.rw); if (n == 0) { '+m.replace('BB',b)+' } }\n// as ._Z1fP2Sb 00b2f4a0\n')
r,D=bat.score('00b2f3c0',V,fl=['-O3']); print(r); g3('00b2f3c0',V); g3('00b2f4a0',W)
