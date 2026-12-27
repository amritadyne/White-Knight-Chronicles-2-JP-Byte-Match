exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
SC='extern "C" int fn_00bc97a0(const char*, const char*);\n'
for a,off in (('00b20f0c',40),('00b212f8',28)):
 O=[]
 h=SC+'struct It { char z[12]; const char* m_12; }; struct Ar { u32 m_0; u32 m_4; It** m_8; It** b() { return m_8; } It** e() { return m_8 + m_4; } }; struct Da { char z[%d]; Ar m; };\nstatic inline bool eq(const char* a, const char* b) { EQ }\n'%off
 for ex in (0,1):
  c='s != 0' if not ex else '__builtin_expect(s != 0, 0)'
  for b in ('Ar& m = p->m; It** i = m.b(); It** e = m.e(); if (i != e) { if (%s) { do { It* t = *i++; if (t->m_12 && fn_00bc97a0(t->m_12, s) == 0) return t; } while (i != e); } else { do { It* t = *i++; if (!t->m_12) return t; } while (i != e); } } return 0;','Ar& m = p->m; It** i = m.b(); It** e = m.e(); if (%s) { for (; i != e; ) { It* t = *i++; if (t->m_12 && fn_00bc97a0(t->m_12, s) == 0) return t; } return 0; } for (; i != e; ) { It* t = *i++; if (!t->m_12) return t; } return 0;'):
   O.append((h.replace('EQ','return a == b;'),b%c))
 A(a,'Da* p, const char* s','P2DaPKc',O,'It*',400)
import bat
s=open(S+'/keep/hj_00b20f0c.cpp').read()
for fl in (['-O2','-funswitch-loops'],['-O3','-funswitch-loops'],['-O3'],['-Os','-funswitch-loops']):
  print(fl,bat.score('00b20f0c',[s],fl=fl)[0])
