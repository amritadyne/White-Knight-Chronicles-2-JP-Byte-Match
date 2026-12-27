from alt import *
s=src('00ae1560'); i=s.index('\nvoid f('); V=[]
def B(at,body,nm=''): V.append(s[:i]+at+'\nvoid f(Mc* p, const char* s, u32 n) { %s }\n// as ._Z1fP2McPKcj 00ae1560\n'%body)
core='if (p->m_104) return; u32 i; u32 k = (p->m_16 >> 3) & 63; if ((p->m_16 += n << 3) < (n << 3)) p->m_20++; p->m_20 += n >> 29; u32 q = 64 - k; if (n >= q) { CP(K, s, q); stub_00ae0980(p, X); for (i = q; i + 63 < n; i += 64) stub_00ae0980(p, SI); k = 0; } else i = 0; CP(K, SI, n - i);'
for K in ('&p->m_24[k]','p->m_24 + k','x + k','&x[k]'):
 for SI in ('&s[i]','s + i'):
  for pre in ('','Mc* t = p; '):
   for cp in ('fn_00bc8580','__builtin_memcpy'):
    b=core.replace('CP',cp).replace('K,',K+',').replace('SI',SI).replace('X)',('x' if 'x' in K else 'p->m_24')+')')
    if 'x' in K: b=b.replace('u32 q =','char* x = p->m_24; u32 q =')
    if pre: b=pre+b.replace('p->','t->')
    B('',b)
I='\nstatic inline void up(Mc* p, const char* s, u32 n) { %s }'
for v in (core.replace('CP','fn_00bc8580').replace('K,','&p->m_24[k],').replace('SI','&s[i]').replace('X)','p->m_24)'),):
  B(I%v.replace('if (p->m_104) return; ',''),'if (!p->m_104) up(p, s, n);'); B(I%v.replace('if (p->m_104) return; ',''),'if (p->m_104) return; up(p, s, n);')
run('00ae1560',V,900)
s=src('00aed2ac'); i=s.index('\nvoid f('); V=[]
al=re.search(r'\nstatic inline void al\(.*',s)[0]
for a in (al,al.replace('a->n = 0; a->p = 0;','a->p = 0; a->n = 0;')):
 for lp in ('for (int i = 0; i != k; i++) { const int* e = (const int*)((int**)v[i])[1]; while (*e) { p->m_100 += stub_00af4fd4(g, *e, &p->m_104.p[p->m_100]); e++; } }','for (int i = 0; i != k; i++) { const int* e = ((const int**)v[i])[1]; for (; *e; e++) p->m_100 = p->m_100 + stub_00af4fd4(g, *e, &p->m_104.p[p->m_100]); }','for (int i = 0; i != k; i++, v++) { const int* e = ((const int**)*v)[1]; for (; *e; e++) p->m_100 = stub_00af4fd4(g, *e, &p->m_104.p[p->m_100]) + p->m_100; }','for (int i = 0; i != k; i++) { const int* e = ((const int**)v[i])[1]; for (; *e; e++) p->m_100 = stub_00af4fd4(g, *e, &p->m_104.p[p->m_100]) + p->m_100; }'):
  for z in ('a','b'):
   aa=a if z=='a' else a
   for g0 in ('void* g = g_01550c04_; ',''):
    l=lp if g0 else lp.replace('(g,','(g_01550c04_,')
    V.append(s[:i].replace(al,aa)+'\nvoid f(Rs* p, void** v, int k) { p->m_100 = 0; al(&p->m_104, 0x10000); %s%s }\n// as ._Z1fP2RsPPvi 00aed2ac\n'%(g0,l))
  
run('00aed2ac',V,900)
