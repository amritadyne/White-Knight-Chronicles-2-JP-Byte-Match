from hv1 import *; from pm import PM2 as A; import itertools
A=A.replace('struct M3 { W a','static inline V4 hsum4(V4 d) { const V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(e, e, 4)); }\nstruct M3 { W a',1)
J=[]
s=A+'''struct B1 { u8 h : 4, l : 4; }; struct QB { u8 y : 4, x : 4, w : 4, z : 4; };
void f_(const u8* p, u32 o_) { W& o = *(W*)o_; BODY }
// as ._Z2f_PKhj 00f9b6e4
'''
init('00f9b6e4',s.replace('BODY',''))
N='muls(o, o, vec_splat(isq(hsum4(vec_madd(o.q, o.q, ZERO()))), 0)); '
D=[('const QB& q = *(const QB*)p; ','q.x','q.y','q.z','q.w'),('const QB q = *(const QB*)p; ','q.x','q.y','q.z','q.w'),('const B1 a = *(const B1*)p, b = *(const B1*)(p + 1); ','a.l','a.h','b.l','b.h'),('const u8 a = p[0]; const u8 b = p[1]; ','a & 15','(a & 0xf0) >> 4','b & 15','(b & 0xf0) >> 4'),('const u8 a = p[0]; const u8 b = p[1]; ','(a & 15)','(u8)(a >> 4)','(b & 15)','(u8)(b >> 4)'),('const u8 a = p[0]; const u8 b = p[1]; ','(a & 15)','(int)((unsigned long long)a >> 4)','(b & 15)','(int)((unsigned long long)b >> 4)'),('const u8 a = p[0]; const u8 b = p[1]; ','(a % 16)','(a / 16)','(b % 16)','(b / 16)'),('const u8 a = p[0]; const u8 b = p[1]; const u8 x = a & 15; const u8 y = a >> 4; const u8 z = b & 15; const u8 w = b >> 4; ','x','y','z','w'),('const u8 a = p[0]; const u8 b = p[1]; const int x = a & 15; const int y = a >> 4; const int z = b & 15; const int w = b >> 4; ','x','y','z','w'),('const u8 a = p[0]; const u8 b = p[1]; const u32 x = a & 15; const u32 y = a >> 4; const u32 z = b & 15; const u32 w = b >> 4; ','x','y','z','w')]
C=['((int)(E) - 7) * (1.0f / 7.0f)','(E - 7) * (1.0f / 7.0f)','((float)((E) - 7)) * (1.0f / 7.0f)','(1.0f / 7.0f) * ((E) - 7)','((E) - 7) / 7.0f']
O=[(0,1,2,3),(1,0,3,2)]
S2=['o.zero(); ','{ const V4 z = ZERO(); o.q = z; } ']
for (a,d),(b,c),(e,o),z,t in itertools.product(enumerate(D),enumerate(C),enumerate(O),range(2),range(2)):
  f=[c.replace('E',d[1+k]) for k in range(4)]
  st=''.join('o.at(%d) = %s; '%(k,f[k]) for k in o) if t==0 else 'const float %s; '%', '.join('f%d = %s'%(k,f[k]) for k in o)+'o.at(0) = f0; o.at(1) = f1; o.at(2) = f2; o.at(3) = f3; '
  J.append((s.replace('BODY',(d[0]+'o.zero(); ' if z else 'o.zero(); '+d[0])+st+N),(a,b,e,z,t)))
print(len(J)); ev(J,out='hp/kw3',top=4); raw(open(S+'/hp/kw3.cpp').read(),n=0,m=30)
