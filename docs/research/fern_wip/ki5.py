from hv1 import *; import itertools
s=open(S+'/hp/ki4.cpp').read(); init('00cc0ca4',s); s=s.replace('static const U4 ones = {0xffffffff,0xffffffff,0xffffffff,0xffffffff};','static inline U4 ON() { const U4 o = {0xffffffff,0xffffffff,0xffffffff,0xffffffff}; return o; }').replace(', ones)',', ON())')
J=[(s,0),(s.replace('vec_all_eq(m, ON())','vec_all_eq(ON(), m)'),1),(s.replace('bool eq3(const W& b, float t) const {','bool eq3(const W& b, float t) const { const U4 o = ON();').replace('m, ON()','m, o'),2)]
s2=J[0][0]
J+=[(s2.replace(' M3 r; ',' M3 r; W* const rp = &r.a; ').replace('((UF&)r).f','((UF*)rp)->f').replace('((UF&)r).i','((UF*)rp)->i').replace('r.col(1)','rp[1]',1).replace('r.col(2)','rp[2]',1),3)]
for n,y in enumerate(['W& y = (&r.a)[1]; W& z = (&r.a)[2];','W& y = r.b; W& z = r.c;','W& y = *(W*)((char*)&r + 16); W& z = *(W*)((char*)&r + 32);']): J.append((s2.replace('W& y = r.col(1); W& z = r.col(2);',y).replace('W& y = r.col(1);',y.split(';')[0]+';').replace('W& z = r.col(2);',y.split('; ')[1]),'y%d'%n))
ev(J,out='hp/ki5',top=8); raw(open(S+'/hp/ki5.cpp').read(),n=0,m=60)
s=open(S+'/best/00c8a870.cpp').read(); init('00c8a870',s); t=s.replace('typedef vector int I4;','typedef vector int I4; static inline U4 ON() { const U4 o = {0xffffffff,0xffffffff,0xffffffff,0xffffffff}; return o; }',1).replace('(U4)vec_splat_s32(-1)','ON()'); print('ON' in t); ev([(s,0),(t,1)],out='hp/ki5b'); raw(open(S+'/hp/ki5b.cpp').read(),n=0,m=30)
