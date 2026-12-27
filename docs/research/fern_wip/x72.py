from alt2 import R
import re
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00d92a68.cpp').read()
cr=re.search(r'void cr\(const hkVc& a, const hkVc& b\) \{ (.*?) \} \};',s).group(1); print(cr)
mr=re.search(r'static inline float mr\(\) \{ (.*?) \} struct',s).group(1); print(mr)
z='const V4 z = {0,0,0,0}; '
C=[z+'const vector unsigned char p = g_01217800; const vector unsigned char n = g_012177f0; V4 x = vec_madd(vec_perm(a.q, a.q, n), vec_perm(b.q, b.q, p), z); q = vec_nmsub(vec_perm(a.q, a.q, p), vec_perm(b.q, b.q, n), x);',
 z+'V4 x = vec_madd(vec_perm(b.q, b.q, g_01217800), vec_perm(a.q, a.q, g_012177f0), z); q = vec_nmsub(vec_perm(a.q, a.q, g_01217800), vec_perm(b.q, b.q, g_012177f0), x);',
 z+'V4 b1 = vec_perm(b.q, b.q, g_01217800); V4 a1 = vec_perm(a.q, a.q, g_012177f0); V4 b2 = vec_perm(b.q, b.q, g_012177f0); V4 a2 = vec_perm(a.q, a.q, g_01217800); q = vec_nmsub(a2, b2, vec_madd(a1, b1, z));',
 z+'V4 b1 = vec_perm(b.q, b.q, g_01217800); V4 a1 = vec_perm(a.q, a.q, g_012177f0); V4 b2 = vec_perm(b.q, b.q, g_012177f0); V4 a2 = vec_perm(a.q, a.q, g_01217800); q = vec_nmsub(b2, a2, vec_madd(b1, a1, z));',
 z+'V4 b1 = vec_perm(b.q, b.q, g_01217800); V4 a1 = vec_perm(a.q, a.q, g_012177f0); V4 b2 = vec_perm(b.q, b.q, g_012177f0); V4 a2 = vec_perm(a.q, a.q, g_01217800); q = vec_nmsub(b2, a2, vec_madd(a1, b1, z));']
M=['float r = 0.01f; for (int i = 0; i < 101; i++) { if (i == 100) return r; r += 0.01f; if (!(r < 1.1f)) break; } return 1.0f;',
'float r = 0.01f; int i = 0; for (;;) { if (++i > 100) return r; r += 0.01f; if (!(r < 1.1f)) return 1.0f; }',
'float r = 0.01f; int i = 0; do { if (i++ == 100) return r; r += 0.01f; } while (r < 1.1f); return 1.0f;',
'float r = 0.01f; for (int i = 100; i > 0; i--) { r += 0.01f; if (r < 1.1f) continue; return 1.0f; } return r;',
'float r = 0.0f; for (int i = 0; i <= 100; i++) { r += 0.01f; if (!(r < 1.1f)) return 1.0f; } return r;',
'float r = 0.0f; for (int i = 0; i < 101; i++) { r += 0.01f; if (r >= 1.1f) return 1.0f; } return r;',
'float r; int i; for (r = 0.01f, i = 0; i < 100; i++, r += 0.01f) { if (!(r < 1.1f)) return 1.0f; } return r;',
'float r; int i; for (r = 0.01f, i = 0; i <= 100; i++, r += 0.01f) { if (!(r < 1.1f)) return 1.0f; } return r;',
'float r = 0.01f; int i = 0; while (r < 1.1f) { if (++i == 101) return r; r += 0.01f; } return 1.0f;',
'float r = 0.01f; int i = 0; while (r < 1.1f) { if (i == 100) return r; r += 0.01f; i++; } return 1.0f;',
'float r = 0.01f; int i = 101; while (r < 1.1f) { if (--i == 0) return r; r += 0.01f; } return 1.0f;']
R('00d92a68',[(cr,C),(mr,M)],show=2500)
import subprocess,bat
for k in (0,1,2,3,7,10):
    t=s.replace(mr,M[k]); t=t if 'wkc2.h' in t else bat.PRE+t
    open('build/try/q_t.cpp','w').write(t)
    o=subprocess.run('python3 tools/try.py build/try/q_t.cpp -d -O3 -fno-strict-aliasing -fno-exceptions'.split(),capture_output=True,text=True).stdout
    print(k,'; '.join(l.split('|')[1].strip()[9:].split('#')[0].strip() for l in o.split('\n') if '|' in l)[-420:])
