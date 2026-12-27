from rf1 import *
import itertools,re
s=open(S+'/keep/cv_00a5c9c4.cpp').read()
V=[]
for d,e in (('ua m_104;','v->m_104'),('Pj m_104;','v->m_104.v')):
 for z in ('E = 0;','{ Pr* q = (Pr*)&E; q->b = 0; q->a = 0; }','{ Pr* q = (Pr*)&E; q->a = 0; q->b = 0; }'):
  for sg in ('const Vv* v_c','Vv* v_c'):
   for kk in ('mk(E)','E'):
    v=s.replace('Pr m_104;',d).replace('mk(v->m_104)',e).replace('v->m_104.b = 0; v->m_104.a = 0;',z.replace('E',e)).replace('const Vv* v_c',sg)
    v=v.replace('struct Kz','typedef u64 __attribute__((aligned(4))) ua; struct __attribute__((packed, aligned(4))) Pj { u64 v; };\nstruct Kz',1)
    V.append(v); V.append(v.replace('void* (*m_16)(void*, u64)','void* (*m_16)(void*, K8)').replace(', %s)'%e,', *(K8*)&%s)'%e)); V.append(v.replace('union K8 {','union __attribute__((packed, aligned(4))) K8 {').replace(d,'K8 m_104;').replace(e+')','v->m_104.v)').replace(e+' =','v->m_104.v ='))
try2('00a5c9c4',V,700)
s=open(S+'/keep/cv_00a30804.cpp').read()
o=re.search(r'E3 v = .*?v\.p = c; ',s)[0]; ca='(*(void (**)(void*))&c->m_1240)(&v); '
V=[]
for i in ('E3 v = { 0, 0, 0 }; ','E3 v = { 0 }; ','E3 v; memset(&v, 0, 12); ','E3 v; memset(&v, 0, sizeof(E3)); ','E3 v = E3(); ','E3 v; v = E3(); '):
 for p in itertools.permutations(('v.id = id; ','v.x = c->m_1244; ','v.p = c; ')):
  V.append(s.replace(o,i+''.join(p)+ca)); V.append(s.replace(o,i+p[0]+p[1]+p[2]+ca).replace('volatile int m_1240','int m_1240')); V.append(V[-1].replace('volatile Cn','Cn').replace('u32 id;','u16 id;'))
try2('00a30804',V,500)
s=open(S+'/keep/cv_00a30948.cpp').read(); V=[]
for i in ('A6 a = { 0 };','A6 a = A6();','A6 a = { 0, 0, 0, 0, 0 };','A6 a; memset(&a, 0, 20);'):
 for al in ('','__attribute__((aligned(8))) ','__attribute__((aligned(16))) '):
  for p in itertools.permutations(('a.c = c;','a.k = 4;','a.n = 1;','c->m_1072 = 4;')):
   V.append(s.replace('A6 a; memset(&a, 0, 20);',i.replace('A6 a',al+'A6 a',1)).replace('a.c = c; a.k = 4; a.n = 1; c->m_1072 = 4;',' '.join(p)))
try2('00a30948',V,700)
s=open(S+'/keep/cv_00b25fc0.cpp').read(); o='((T20*)(b + t->m_4))[i].a = v;'; V=[]; assert o in s
for x in ('((T20*)(t->m_4 + b))[i].a = v;','((T20*)(b + (u32)t->m_4))[i].a = v;','(i + (T20*)(b + t->m_4))->a = v;','*(int*)(i * 20 + (b + t->m_4)) = v;','*(int*)(i * 20 + (u32)(b + t->m_4)) = v;','{ T20* q = (T20*)(b + t->m_4); q += i; q->a = v; }','{ T20* q = (T20*)(b + t->m_4); q[i].a = v; }','((T20*)(b + t->m_4) + i)->a = v;','{ T20& q = ((T20*)(b + t->m_4))[i]; q.a = v; }','((T20*)((char*)b + (u32)t->m_4))[i].a = v;','((T20*)((u32)t->m_4 + b))[i].a = v;','{ u32 q = i * 20; *(int*)(q + (b + (u32)t->m_4)) = v; }','{ u32 q = i * 20; *(int*)((b + (u32)t->m_4) + q) = v; }'):
 for bt in ('u32 b = fn_00b2efcc(this);','char* b = (char*)fn_00b2efcc(this);'):
  for y in ('volatile ',''):
   v=s.replace(o,x).replace('u32 b = fn_00b2efcc(this);',bt)
   if 'char* b' in bt: v=v.replace('b + t->m_4','b + (u32)t->m_4').replace('t->m_4 + b))','(u32)t->m_4 + b))').replace('(b + m_4); if (t->m_0 > i)','(b + m_4); if (t->m_0 > i)')
   V.append(v if y else v.replace('volatile int a','int a').replace('ile int a','ile int a')); V.append(v.replace('char* m_4;','u32 m_4;'))
try2('00b25fc0',V,600)
