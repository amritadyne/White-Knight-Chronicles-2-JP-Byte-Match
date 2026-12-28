from ja1 import *
s=open(S+'/hp/ja2.cpp').read(); init('00fc5e80',s)
i=s.index('  if (s->m_2c->m_10 == k)', s.index('Ob::Ob(')); j=s.index('  m_18.m_0 = k'); b=s[i:j]
m=re.match(r'  if \(s->m_2c->m_10 == k\) (\{.*?\}\s*)\n?\s*else (\{.*\})\s*$',b,re.S)
A,Bb=m.group(1),m.group(2)
J=[]
for c in ('s->m_2c->m_10 != k','k != s->m_2c->m_10'):
  for q in (Bb,Bb.replace('const int j = v[i];','const int j = s->m_20[i];')):
    J.append((s[:i]+'  if (%s) %s\n  else %s\n'%(c,q,A)+s[j:],(c,q==Bb)))
ev(J,out='hp/ja3'); r=open(S+'/hp/ja3.cpp').read(); show(r,w=170); raw(r,n=0,m=60)
