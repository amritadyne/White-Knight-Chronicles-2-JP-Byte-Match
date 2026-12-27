exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
import itertools,sys
ST='struct St { u32 m_0; int m_4; u32 m_8; u32 m_12; int m_16; int m_20; int m_24; };\n'
MC='#define ER(x) { s->m_24 = x; return 0; }\n'
MC2='static inline u32 fail(St* s, int e) { s->m_24 = e; return 0; }\n#define ER(x) return fail(s, x);\n'
T=[('s->m_0 != 0xABCDBCBA','s->m_0 == 0xABCDBCBA','5'),('s->m_24','!s->m_24','s->m_24'),('s->m_8 <= s->m_12','s->m_8 > s->m_12','2'),('!s->m_12','s->m_12','2'),('s->m_8 - s->m_12 < N','s->m_8 - s->m_12 >= N','8')]
def build(R,forms,ts):
    s=R
    for (bad,good,e),f in reversed(list(zip(ts,forms))):
        if f=='s': s='if (%s) ER(%s) %s'%(bad,e,s)
        elif f=='n': s='if (%s) { %s } ER(%s)'%(good,s,e)
        elif f=='e': s='if (%s) ER(%s) else { %s }'%(bad,e,s)
    return s
which=sys.argv[1]
for a,fa,fb,t,n in (('00a4163c','fn_00a40210','fn_00a40248','int',4),('00a4176c','fn_00a40158','fn_00a4017c','s16',2),('00a4189c','fn_00a400d0','fn_00a400ec','s8',1)):
 if a!=which: continue
 O=[]
 X='extern "C" { int %s(void*, int); int %s(const void*, void*); }\n'%(fa,fb)
 E='s->m_12 += %d; return 1;'%n
 a1='%s((void*)s->m_12, *v)'%fa; b1='%s((void*)s->m_12, v)'%fb
 ts=[tuple(x.replace('N',str(n)) for x in y) for y in T]
 if n==1: ts=ts[:4]
 for R in ('int r = -1; if (s->m_16 == 1) r = %s; else if (s->m_16 == 2) r = %s; if (r) ER(0) '%(a1,b1)+E,'int r; if (s->m_16 == 1) r = %s; else if (s->m_16 == 2) r = %s; else ER(0) if (r) ER(0) '%(a1,b1)+E,'int r = -1; if (s->m_16 == 1) r = %s; else if (s->m_16 == 2) r = %s; if (!r) { '%(a1,b1)+E+' } ER(0)','bool r = false; if (s->m_16 == 1) r = %s == 0; else if (s->m_16 == 2) r = %s == 0; if (r) { '%(a1,b1)+E+' } ER(0)'):
  for f in itertools.product('sn',repeat=len(ts)):
   for m in (MC,MC2): O.append((ST+m+X,build(R,f,ts)))
 go(a,'St* s, %s* v'%t,'P2StP'+{'int':'i','s16':'s','s8':'a'}[t],O,'u32')
M='extern "C" { void* fn_00bc8580(void*, const void*, u32); void* fn_00bc80a0(void*, int, u32); }\n'
if which=='00a41278':
 ts=[tuple(x.replace('N','n') for x in y) for y in T]
 O=[]
 for k in (0,1):
  t2=ts[:4]+[('!d','d','2')]+ts[4:]
  if k: t2=ts[:3]+[('!s->m_12 || !d','s->m_12 && d','2')]+ts[4:]
  for f in itertools.product('sn',repeat=len(t2)):
   for R in ('if (s->m_16 == 1) fn_00bc8580((void*)s->m_12, d, n); else if (s->m_16 == 2) fn_00bc8580(d, (void*)s->m_12, n); s->m_12 = s->m_12 + n; return 1;','if (s->m_16 == 1) fn_00bc8580((void*)s->m_12, d, n); else if (s->m_16 == 2) fn_00bc8580(d, (void*)s->m_12, n); u32 q = s->m_12; s->m_12 = q + n; return 1;'): O.append((ST+MC+M,build(R,f,t2)))
 go('00a41278','St* s, void* d, u32 n','P2StPvj',O,'u32')
if which=='00a413ac':
 ts=[tuple(x.replace('N','n') for x in y) for y in T]
 O=[]
 for R in ('if (s->m_16 == 1) fn_00bc80a0((void*)s->m_12, 0, n); s->m_12 = s->m_12 + n; return 1;','if (s->m_16 == 1) fn_00bc80a0((void*)s->m_12, 0, n); u32 q = s->m_12; s->m_12 = q + n; return 1;'):
  for f in itertools.product('sn',repeat=len(ts)): O.append((ST+MC+M,build(R,f,ts)))
 go('00a413ac','St* s, u32 n','P2Stj',O,'u32')
