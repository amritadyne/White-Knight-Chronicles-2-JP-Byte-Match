exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
b=open(S+'/gm/u2_00b5de60.cpp').read()
O=[];V=[]
CA=['case 5: m |= 1; break;','case 7: m |= 2; break;','case 9: m |= 4; break;','case 11: m |= 8; break;']
HH=[]
for p in itertools.permutations(CA):
 q=' '.join(p)
 HH.append(('static inline void bt(u32& m, u32 k) { switch (k) { %s } }\n'%q,'bt(m, a->k);'))
 HH.append(('static inline void bt(u32& m, u32 k) { switch (k) { %s default: break; } }\n'%q,'bt(m, a->k);'))
HH.append(('static inline u32 bt(u32 k) { switch (k) { case 5: return 1; case 7: return 2; case 9: return 4; case 11: return 8; } return 0; }\n','m |= bt(a->k);'))
HH.append(('static inline void bt(u32& m, u32 k) { if (k == 7) m |= 2; else if (k == 5) m |= 1; else if (k == 9) m |= 4; else if (k == 11) m |= 8; }\n','bt(m, a->k);'))
HH.append(('static inline void bt(u32& m, u32 k) { if (k == 5) { m |= 1; return; } if (k == 7) { m |= 2; return; } if (k == 9) { m |= 4; return; } if (k == 11) m |= 8; }\n','bt(m, a->k);'))
L0='for (u32 j = 0; j < n; j++, a++) { bt(m, a->k); }'; assert L0 in b
i=b.index('static inline void bt'); e=b.index('\n',i)+1
for h,k in HH:
 for lp in (L0,'for (u32 j = 0; j < n; j++) { bt(m, a->k); a++; }','for (u32 j = 0; j < n; a++, j++) { bt(m, a->k); }','for (u32 j = 0; j < n; j++) { bt(m, a[j].k); }','for (u32 j = n; j != 0; j--) { bt(m, a->k); a++; }'):
  x=b[:i]+h+b[e:]; x=x.replace(L0,lp.replace('bt(m, a->k);',k) if 'a[j]' not in lp else lp.replace('bt(m, a[j].k);',k.replace('a->k','a[j].k'))).replace('00b5de60','00b5dd18'); V.append(x)
import bat
r,D=bat.score('00b5dd18',V,fl=['-O2']); k=r.index(min(r)); print(sorted(r)[:5],k); bat.show('00b5dd18',D[k],700) if r[k] else 0
open(S+('/keep/hj_00b5dd18.cpp' if r[k] else '/gm/u2_00b5dd18.cpp'),'w').write(V[k])
h='''struct Tm { char z[16]; u32 m_16; char y[30]; u16 m_50; char x[12]; u32 m_64; u32 m_68; u32 m_72; };
static inline char* f3(const void* t, u32 i, u32 b) { return (char*)t + i + b; }
static inline char* f4(const void* t, u32 b, u32 i) { return (char*)t + i + b; }
static inline char* f5(const void* t, u32 b, u32 i) { return (char*)t + b + i; }
static inline char* f6(u32 b, u32 i, const void* t) { return (char*)t + i + b; }
'''
O=[]
for e in ('f3(t, t->m_64, t->m_16)','f4(t, t->m_16, t->m_64)','f5(t, t->m_64, t->m_16)','f6(t->m_16, t->m_64, t)'):
 for ps in ('int* p = (int*)EE; u16 n = t->m_50;','u16 n = t->m_50; int* p = (int*)EE;'):
  for lp in ('for (u16 i = 0; i != n; i++) if (p[i] == id) return i; return n;','u16 i = 0; for (; i != n; i++) if (p[i] == id) break; return i;','u16 i = 0; for (; i < n; i++) if (p[i] == id) break; return i;','for (u16 i = 0; i < n; i++) if (p[i] == id) return i; return n;','for (int i = 0; i < n; i++) if (p[i] == id) return i; return n;','for (u32 i = 0; i < n; i++) if (p[i] == id) return i; return n;','int r = n; for (u32 i = 0; i != n; i++) if (p[i] == id) { r = i; break; } return r;','for (u32 i = 0; i != n; i++, p++) if (*p == id) return i; return n;','for (u32 i = 0; i != n; i++) if (p[i] == id) return (u16)i; return n;'):
   O.append((h,ps.replace('EE',e)+' '+lp))
for rt in ('int','s16','u16'):
 A('00b60a50','const Tm* t, int id','PK2Tmi',O,rt,500)
O=[]
h2=h+'extern "C" void fn_00bc8580(void*, const void*, u32);\nstatic inline void cp(void* o, const void* s, u32 n) { fn_00bc8580(o, s, n); }\n'
for e in ('f3(t, t->m_72, t->m_16)','f4(t, t->m_16, t->m_72)','f5(t, t->m_72, t->m_16)','f6(t->m_16, t->m_72, t)'):
 for nn in ('u32 n = t->m_50; if (n > m) n = m;','u32 n = t->m_50 > m ? m : t->m_50;','u32 n = t->m_50; u32 k = n > m ? m : n; n = k;','u32 n = m < t->m_50 ? m : t->m_50;'):
  for q in ('fn_00bc8580(o, EE, n * 48);','cp(o, EE, n * 48);','const void* s = EE; fn_00bc8580(o, s, n * 48);','fn_00bc8580(o, EE, (n << 6) - (n << 4));'): O.append((h2,nn+' '+q.replace('EE',e)))
A('00b60c30','const Tm* t, void* o, u32 m','PK2TmPvj',O,'void',500)
