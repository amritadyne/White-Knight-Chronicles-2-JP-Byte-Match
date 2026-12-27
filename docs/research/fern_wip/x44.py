from alt2 import R
import re
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00dceb28.cpp').read()
i=s.index('inline void BA::q('); B=s[i:s.index('// as')]
q,m=B.split('\n')[:2]
body=q[q.index('{'):]
def st(sig,call,pre=''): 
    b=body
    for n in ('m_12','m_16','m_8;'): b=re.sub(r'(?<![\w.>])'+re.escape(n),pre+n,b)
    return sig+b+'\n'+m.replace('q(a, b, i, q_)',call)+'\n'
V=[st('static inline void sq(BA* t, const Cd& a, const Cd& b, const In& i, PC& o) ','sq(this, a, b, i, q_)','t->'),
 st('static inline void sq(BA& t, const Cd& a, const Cd& b, const In& i, PC& o) ','sq(*this, a, b, i, q_)','t.'),
 st('static inline void sq(const BA* t_, const Cd& a, const Cd& b, const In& i, PC& o) ','sq(this, a, b, i, q_)','((BA*)t_)->'),
 st('static inline void sq(u32 t, const Cd& a, const Cd& b, const In& i, PC& o) ','sq((u32)this, a, b, i, q_)','((BA*)t)->'),
 st('static inline void sq(void* t, const Cd& a, const Cd& b, const In& i, PC& o) ','sq(this, a, b, i, q_)','((BA*)t)->'),
 st('static inline void sq(Ag** t, const Cd& a, const Cd& b, const In& i, PC& o) ','sq(&m_12, a, b, i, q_)','').replace('m_12->','t[0]->').replace('!m_16','!t[1]').replace('m_16','t[1]').replace('m_8;','((Mg**)t)[-1];'),
 q+'\n'+m.replace(' q(a',' BA* t = this; t->q(a')+'\n',
 q+'\n'+m.replace(' q(a',' BA* t = (BA*)(u32)this; t->q(a')+'\n',
 q.replace('{','{ BA* t = this; ',1).replace(' m_12->',' t->m_12->')+'\n'+m+'\n',
 q.replace('BA::q','AA::q')+'\n'+m+'\n']
W=[(B,V)]
c=re.search(r'struct BA : Ag \{.*?\};',s).group(0)
print(c)
R('00dceb28',W)
