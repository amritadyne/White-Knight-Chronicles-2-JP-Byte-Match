exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
for os_,cp in (('struct Oo { u8 c[8]; };','*o = *(const Oo*)a->m_4;'),('struct Oo { u8 c[8]; };','__builtin_memcpy(o, a->m_4, 8);'),('struct Oo { u8 c[8]; };','for (int i = 0; i < 8; i++) o->c[i] = a->m_4[i];'),('struct Oo { u8 a, b, c, d; u8 e, f, g, h; };','*o = *(const Oo*)a->m_4;'),('struct Oo { u8 c[8]; };',' '.join('o->c[%d] = a->m_4[%d];'%(i,i) for i in range(8)))):
 for pq in (0,1):
  for t3 in ('Pp t; %s(&t, a->m_4); ((Pp*)o)->a = t.a; ((Pp*)o)->b = t.b;','Pp t; %s(&t, a->m_4); *(Pp*)o = t;'):
   for ini in ('if (!a || !fam || !o || !p || !q) return 3; *p = a->m_20; *fam = a->m_0; *q = 0;','if (!a || !fam || !o || !p || !q) return 3; *q = 0; *p = a->m_20; *fam = a->m_0;'):
    h=os_+' struct Pp { int a, b; }; struct Ad { u32 m_0; u8 m_4[16]; u32 m_20; };\n'+(X('void','00a3cfac','void*, const void*') if pq else stub('void','stub_00a3cfac','void*, const void*'))
    fn='fn_00a3cfac' if pq else 'stub_00a3cfac'
    O.append((h,ini+' switch (a->m_0) { case 4: case 5: case 8: %s return 0; case 1: case 2: case 3: { %s return 0; } case 6: case 7: %s *q = a->m_20; return 0; default: return 3; }'%(cp,t3%fn,cp)))
A('00a2d648','const Ad* a, u32* fam, Oo* o, u16* p, u16* q','PK2AdPjP2OoPtS6_',O,'u32',1200)
