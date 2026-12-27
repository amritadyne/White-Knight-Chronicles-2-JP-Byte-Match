import os,re,glob
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
s=open(S+'/tym/p6_00b07e74.cpp').read()
V=[s.replace('g_01550424 + 16','lbl_01550424 + 16'),s.replace('g_01550424 + 16','&lbl_01550424[16]'),s.replace('extern char* g_01550424','struct Gg { char z[16]; char m[8]; }; extern Gg g_01550424').replace('g_01550424 + 16','g_01550424.m')]
V+=[v.replace('(char*)','(void*)') for v in V]
r,D=bat.score('00b07e74',V,fl=['-O2','-fpermissive']); print(r); bat.show('00b07e74',D[r.index(min(r))],600); go('00b07e74',V)
print('---')
s=s.replace('16 + g_01550424','lbl_01550424 + 16')
T='r->m_28 = (Hd*)(r->m_16 + r->m_4); r->m_0 = 3; r->m_24 = r->m_16;'; assert T in s
V=[]
for m4 in ('const char* m_4','u32 m_4','int m_4','void* m_4'):
 for al in ('Hd* m_28','ua m_28x; Hd* m_28'):
  for x in (T,'r->m_24 = r->m_16; r->m_28 = (Hd*)(r->m_24 + (u32)r->m_4); r->m_0 = 3;','u32 e = r->m_16; r->m_28 = (Hd*)(e + (u32)r->m_4); r->m_0 = 3; r->m_24 = e;','r->m_28 = at(r->m_16, (u32)r->m_4); r->m_0 = 3; r->m_24 = r->m_16;','r->m_28 = at((u32)r->m_4, r->m_16); r->m_0 = 3; r->m_24 = r->m_16;','r->m_28 = ap((char*)r->m_4, r->m_16); r->m_0 = 3; r->m_24 = r->m_16;','u32 e = r->m_16; r->m_28 = (Hd*)((char*)r->m_4 + e); r->m_24 = e; r->m_0 = 3;','r->m_28 = (Hd*)((char*)r->m_4 + r->m_16); r->m_24 = r->m_16; r->m_0 = 3;','r->m_24 = r->m_16; r->m_28 = (Hd*)((char*)r->m_4 + r->m_24); r->m_0 = 3;','r->m_28 = aq(r); r->m_0 = 3; r->m_24 = r->m_16;'):
   if 'x;' in al: continue
   y=s.replace('const char* m_4',m4).replace(T,x).replace('static inline void cl(','static inline Hd* at(u32 a, u32 b) { return (Hd*)(a + b); }\nstatic inline Hd* ap(char* a, u32 b) { return (Hd*)(a + b); }\nstatic inline Hd* aq(Rg* r) { u32 o = r->m_16; return (Hd*)(o + (u32)r->m_4); }\nstatic inline void cl(')
   y=y.replace('r->m_4 = fn_00b34268(','r->m_4 = (%s)fn_00b34268('%m4[:-4]); V.append(y)
go('00b07e74',V)
