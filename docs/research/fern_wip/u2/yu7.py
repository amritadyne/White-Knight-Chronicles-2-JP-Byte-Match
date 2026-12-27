from alt import *
import random
s=src('00ab7fc0'); s=s.replace('u64 m_32a : 2; u64 m_32 : 62;','u64 m_32a : 1; u64 m_32b : 1; u64 m_32 : 30; u64 m_32d : 32;').replace('struct En { int m_0; int y0','struct En { u64 m_0').replace('if (g_0141c5d8_.m_24 & 2)','if (__builtin_expect(g_0141c5d8_.m_24 & 2, 0))')
s2=s.replace('if (__builtin_expect(g_0141c5d8_.m_24 & 2, 0))','if (__builtin_expect((g_0141c5d8_.m_24 & 2) != 0, 0))')
V=[s,s2]; a='p->m_228[i].m_0 = 2; p->m_228[i].m_24 = 0; '; b='p->m_228[i].m_32a = 0;'
for q in (s,s2):
  for x in ('p->m_228[i].m_32a = 0; '+a,a.split('; ')[1]+'; '+a.split('; ')[0]+'; '+b+' ','{ En* e = &p->m_228[i]; e->m_0 = 2; e->m_24 = 0; e->m_32a = 0; } ','{ En* e = &p->m_228[i]; e->m_24 = 0; e->m_0 = 2; e->m_32a = 0; } '): V.append(q.replace(a+b,x))
run('00ab7fc0',V,700)
s=src('00ab7e18'); m=re.search(r'p->m_8 = 0x63616368;.*?p->m_264 = 0;|p->m_216 = 0;.*?p->m_8 = 0x63616368;',s); L=[x.strip()+';' for x in m[0].split(';') if x.strip()]
s=s.replace('if (!p->m_228) {','if (__builtin_expect(!p->m_228, 0)) {').replace('p->m_228 = (En*)g_0141c5d8_.m_8->v0(','En* e = p->m_228 = (En*)g_0141c5d8_.m_8->v0(').replace('if (p->m_228) fn_00bc80a0(p->m_228,','if (e) fn_00bc80a0(e,')
D={re.search(r'm_(\d+)',x)[1]:x for x in L}
def o(l): return ' '.join(D[k] for k in l.split())
Or=['8 216 217 218 219 220 224 228 232 236 240 248 256 260 264','218 236 216 240 217 248 220 256 224 260 8 264 219 228 232','216 217 218 219 220 224 228 232 236 240 248 256 260 264 8','236 240 248 256 260 264 8 219 228 232 218 216 217 220 224','218 216 217 220 224 8 219 228 232 236 240 248 256 260 264','236 240 248 256 260 264 218 216 217 220 224 8 219 228 232']
V=[]
for ty in ('s64 m_264','u64 m_264'):
 for q in ('bool m_216, m_217, m_218, m_219;','u8 m_216, m_217, m_218, m_219;'):
  for z in Or: V.append(s.replace(m[0],o(z)).replace('u8 m_216, m_217, m_218, m_219;',q).replace('u8 m_232','bool m_232' if q[0]=='b' else 'u8 m_232'))
run('00ab7e18',V,900)
