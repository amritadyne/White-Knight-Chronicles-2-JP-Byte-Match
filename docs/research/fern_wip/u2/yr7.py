exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
I='struct Vc { int a, b, c; }; struct Nd { int a, b; }; struct Fx { int m_0, m_4, m_8, m_12; Nd m_16, m_24; Vc m_32; Nd m_44, m_52, m_60, m_68, m_76; Vc m_84, m_96, m_108; Nd m_120; };\nstatic inline void n(Nd* q) { q->b = 0; q->a = 0; }\nstatic inline void v(Vc* q) { q->c = 0; q->b = 0; q->a = 0; }\nstatic inline void n2(Nd* q) { q->a = 0; q->b = 0; }\nstatic inline void v2(Vc* q) { q->a = 0; q->b = 0; q->c = 0; }\n'
for a,b in (('n','v'),('n2','v2'),('n','v2'),('n2','v')):
 for hd in ('p->m_0 = 0; p->m_4 = 0; p->m_8 = 0; p->m_12 = 0; ','n((Nd*)&p->m_0); n((Nd*)&p->m_8); '):
  O.append((I,hd.replace('n(',a+'(')+''.join('%s(&p->m_%d); '%(b if k in (32,84,96,108) else a,k) for k in (16,24,32,44,52,60,68,76,84,96,108,120))))
A('00af7d1c','Fx* p','P2Fx',O,'void',900)
