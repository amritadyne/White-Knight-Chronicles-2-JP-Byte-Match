from hv1 import *; import itertools
s=open(S+'/hp/jy3.cpp').read(); init('00e896cc',s)
j=s.rindex('rcp(i, m_96.q)'); t=s[:j]+'rcp(i, m_144.q)'+s[j+len('rcp(i, m_96.q)'):]; t=t.replace('m_112, m_128;','m_112, m_128, m_144;')
ev([(s,'0'),(t,'t')],out='hp/jy5'); raw(open(S+'/hp/jy5.cpp').read(),n=0,m=40)
