from hv1 import *; import itertools
s=open(S+'/hp/jy1.cpp').read(); init('00e896cc',s)
t=s.replace('static inline void rcp(hkV& o, const hkV& a) {','static inline void rcp(hkV& o, V4 a_) { const hkV& a = *(hkV*)0;').replace('const hkV& a = *(hkV*)0;','').replace('vec_sel(a.q,','vec_sel(a_,').replace('rcp(i, m_96)','rcp(i, m_96.q)').replace('rcp(m_80, m_96)','rcp(m_80, m_96.q)')
U=s.replace('rcp(i, m_96)','rcp(i, (&m_64)[2])'); 
ev([(s,'0'),(t,'t'),(U,'u'),(t.replace('rcp(i, m_96.q)','rcp(i, ((hkV*)this)[6].q)'),'v')],out='hp/jy3'); raw(open(S+'/hp/jy3.cpp').read(),n=0,m=40)
