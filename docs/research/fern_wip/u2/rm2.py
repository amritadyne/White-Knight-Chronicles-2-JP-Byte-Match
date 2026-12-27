from rf1 import *
import itertools,re
s=open(S+'/keep/cv_00a30804.cpp').read()
o=re.search(r'E3 v = .*?v\.p = c; ',s)[0]; ca='(*(void (**)(void*))&c->m_1240)(&v); '
V=[]
for al in ('','__attribute__((aligned(8))) ','__attribute__((aligned(16))) '):
 for i in ('E3 v; __builtin_memset(&v, 0, 12); ','E3 v = { 0 }; ','E3 v; Z3* zz = (Z3*)&v; zz->a = 0; zz->b = 0; '):
  for p in itertools.permutations(('v.id = id; ','v.x = c->m_1244; ','v.p = c; ')):
   for y in (0,1):
    v=s.replace(o,al+i+''.join(p)+ca).replace('void f(','struct Z3 { u64 a; u32 b; };\nvoid f(')
    V.append(v.replace('volatile int m_1240','int m_1240') if y else v)
try2('00a30804',V,500)
s=open(S+'/keep/cv_00a30948.cpp').read(); V=[]
for al in ('','__attribute__((aligned(8))) ','__attribute__((aligned(16))) '):
 for i in ('A6 a; __builtin_memset(&a, 0, 20);','A6 a = { 0 };'):
  for p in itertools.permutations(('a.c = c;','a.k = 4;','a.n = 1;','c->m_1072 = 4;')):
   V.append(s.replace('A6 a; memset(&a, 0, 20);',al+i).replace('a.c = c; a.k = 4; a.n = 1; c->m_1072 = 4;',' '.join(p)))
try2('00a30948',V,700)
s=open(S+'/keep/cv_00a5c9c4.cpp').read(); V=[]
s=s.replace('struct Kz','typedef u64 __attribute__((aligned(4))) ua; struct __attribute__((packed, aligned(4))) Pj { u64 v; };\nstruct Kz',1).replace('Pr m_104;','ua m_104;').replace('mk(v->m_104)','v->m_104')
o='v->m_104.b = 0; v->m_104.a = 0;'
for z in ('v->m_104 = 0;','*(Pj*)&v->m_104 = (Pj){0};','{ Pj z = { 0 }; *(Pj*)&v->m_104 = z; }','*(Pr*)&v->m_104 = (Pr){0, 0};','{ Pr z = { 0, 0 }; *(Pr*)&v->m_104 = z; }','__builtin_memset(&v->m_104, 0, 8);','{ K8 k; k.v = 0; *(Pr*)&v->m_104 = *(Pr*)&k; }','{ Pr* q = (Pr*)&v->m_104; q->a = q->b = 0; }','{ Pr* q = (Pr*)&v->m_104; q->b = q->a = 0; }','{ volatile Pr* q = (volatile Pr*)&v->m_104; q->a = 0; q->b = 0; }'):
 for sg in ('const Vv* v_c','Vv* v_c'):
  for kk in ('K8 o =','u64 o ='):
   v=s.replace(o,z).replace('const Vv* v_c',sg)
   if 'u64' in kk: v=v.replace('K8 (*m_20)','u64 (*m_20)').replace('(*m_12)(void*, K8)','(*m_12)(void*, u64)').replace('K8 o =',kk)
   V+= [v, re.sub(r'if \(t\) (\{.*?o\); \})',r'if (t != 0) \1',v), v.replace('stub_00a5c778(void*) {','stub_00a5c778(void*) throw() {')]
try2('00a5c9c4',V,700)
import bat
r,D=bat.score('00a5c9c4',V,fl=['-O3']); print(min(r))
