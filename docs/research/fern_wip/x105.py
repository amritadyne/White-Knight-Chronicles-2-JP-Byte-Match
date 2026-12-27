from alt2 import R
import re,os
S=os.environ['S']; t=open(S+'/keep/hj_00f59a08.cpp').read()
c=re.search(r'Wc\(\) [^}]*\}',t).group(0)
G='g_0141e160[6]'
R('00f59a08',[(c,['Wc() { m_48 = %s; m_44 = %s; m_9 = 2; m_8 = false; }'%(G,G),'Wc() { m_9 = 2; m_44 = %s; m_48 = %s; m_8 = false; }'%(G,G),'Wc() { m_44 = %s; m_9 = 2; m_48 = %s; m_8 = false; }'%(G,G),'Wc() { m_44 = %s; m_48 = %s; m_9 = 2; m_8 = false; }'%(G,G),'Wc() : m_44(%s) { m_48 = %s; m_9 = 2; m_8 = false; }'%(G,G),'Wc() { m_8 = false; m_44 = %s; m_48 = %s; m_9 = 2; }'%(G,G),'Wc() : m_44(%s), m_48(%s) { m_9 = 2; m_8 = false; }'%(G,G),
 'Wc() { m_9 = 2; m_8 = false; m_44 = %s; m_48 = %s; }'%(G,G)]),
('float m_44, m_48;',['float m_44; float m_48;']),
('w->m_44 = m_44; w->m_48 = m_48;',['w->m_48 = m_48; w->m_44 = m_44;'])],show=500)
u=open(S+'/keep/hj_00e41650.cpp').read()
g=re.search(r'if \(m_196.m_bool == 0\) \{ (s = m_40\[0\];) \} else \{(.*)\} (s->ad\(e\); s->m_36)',u)
w=g.group(0)
R('00e41650',[(w,['if (m_196) {%s} else { %s } %s'%(g.group(2),g.group(1),g.group(3)),'if (!m_196) { s = m_40[0]; s->ad(e); s->m_36 = e->m_208; return; } %s %s'%(g.group(2),g.group(3)),'s = m_40[0]; if (m_196) {%s} %s'%(g.group(2),g.group(3))]),
('void ad(En* e)',['u8 gf() const { return f; } void ad(En* e)']),
('t->f != 0',['t->gf() != 0','t->gf()'])]+[(x,['']) for x in []],show=1500)
