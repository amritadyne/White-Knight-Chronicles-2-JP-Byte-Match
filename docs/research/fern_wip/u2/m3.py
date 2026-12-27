zz=open(__import__('os').environ['S']+'/u2/l9.py').read()
exec(zz.split("P5=[]")[0]); P5=[]
C="stub_00a5e5c4(0, 0, a, b, -1, 1 << q->m_12)"
A='E.m_0 = m.a; E.m_4 = m.b; E.m_8 = m.c; E.m_12 = m.d; E.m_16 = m.e; E.m_20 = m.f; E.m_32 = m.i;'
ST='static Ms __attribute__((noinline)) stub_00a5e5c4(int, int, int, int, u32, int) { Ms r; __asm__ volatile ("" : "=m"(r) : : "memory"); return r; }\n'
for tl in ('e.m_72 = q; e.m_24 = e.m_36; e.m_28 = fn_00a5c6e4;','e.m_24 = e.m_36; e.m_28 = fn_00a5c6e4; e.m_72 = q;'):
 for c9 in ('*(R9*)e.m_36 = q->m_28;','for (int k = 0; k < 9; k++) e.m_36[k] = q->m_28.v[k];','e.m_36[0] = q->m_28.v[0]; e.m_36[1] = q->m_28.v[1]; e.m_36[2] = q->m_28.v[2]; e.m_36[3] = q->m_28.v[3]; e.m_36[4] = q->m_28.v[4]; e.m_36[5] = q->m_28.v[5]; e.m_36[6] = q->m_28.v[6]; e.m_36[7] = q->m_28.v[7]; e.m_36[8] = q->m_28.v[8];'):
  for f in ('const Ms& m = %s; %s'%(C,A.replace('E.','e.')),'fl(&e, %s);'%C,'fr(e, %s);'%C):
   P5.append(('extern "C" void* memcpy(void*, const void*, unsigned int);\n'+h+ST+'static inline void fl(Ev* e, Ms m) { %s }\nstatic inline void fr(Ev& e, const Ms& m) { %s }\n'%(A.replace('E.','e->'),A.replace('E.','e.')),'int r = -26; if (q->m_8 == 0) { Ev e; %s %s %s r = g_013544c4_.m_12(s, &e); ((int*)q)[13] = s->m_68; q->m_8 = s->m_68; } return r;'%(f,c9,tl)))
go('00a5c228','Rq* q, Sb* s, int a, int b','P2RqP2Sbii',P5,'int',900)
