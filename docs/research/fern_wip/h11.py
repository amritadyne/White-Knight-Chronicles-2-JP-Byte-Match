from h10 import *
b0=ap(b,HL,rp((DG,DF['h'])),EZ['nc'])
QI="const signed char* q = g.my()"; TD='template <> inline Bs<signed char>::~Bs() { tidy(true, 0); }'
def dd(n): return rp((TD,'template <> inline Bs<signed char>::~Bs() { %s%stidy(true, 0); }'%('u32 q_ = m_n; ' if n else '',''.join('q_ = q_ * %d + 1; '%(3+i%20) for i in range(n)))))
F={'0':rp(),'p':rp((QI,"const char* q = (const char*)g.my()")),'pp':rp((QI,"const char* q = (char*)g.my()"),("gs.at(gi) > *q","*q < gs.at(gi)")),
'r1':rp(("*q != gs.at(gi)","gs.at(gi) != *q")),'r2':rp(("*q != gs.at(gi)","gs.at(gi) != *q"),("gs.at(gi) > *q","*q < gs.at(gi)")),
'v':rp(("template <> struct Tr<signed char>","static inline const char* cq_(const signed char* p) { return (const char*)p; }\ntemplate <> struct Tr<signed char>"),(QI,"const char* q = cq_(g.my())")),
'vr':rp(("template <> struct Tr<signed char>","static inline const char* cq_(const signed char* p) { return (const char*)p; }\ntemplate <> struct Tr<signed char>"),(QI,"const char* q = cq_(g.my())"),("gs.at(gi) > *q","*q < gs.at(gi)"))}
if __name__=='__main__':
  ev([(ap(b0,F[f],dd(n)),f+str(n)) for f in F for n in (0,20,40,60,70)],out='gw11')
