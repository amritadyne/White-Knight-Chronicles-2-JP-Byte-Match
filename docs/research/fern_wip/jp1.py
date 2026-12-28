from hv1 import *; import gmk,itertools
s=open(S+'/hp/jo9_1.cpp').read(); init('00e7281c',s); s=s[:s.index('// as')]
s=s.replace('_ZN2CK1fEhf','')
J=[]
for ty in ('u8','int','u32','s8','short','u16','unsigned long','s64','bool','char'):
  for o in ('o(21); o((u8)id);','o(21); o(id & 255);','o(21); o(id);','m_s->m_28.pb(21); m_s->m_28.pb((u8)id);','{ const int c = 21; m_s->m_28.pb(c); } { const int c = (u8)id; m_s->m_28.pb(c); }','const int k = (u8)id; o(21); o(k);','o(21); { union { u8 b; } z; z.b = id; o(z.b); }'):
    u=s.replace('int f(u8 id, float w);','int f(%s id, float w) __asm__("fx_");'%ty).replace('int CK::f(u8 id, float w)','int CK::f(%s id, float w)'%ty).replace('o(21); o(id);',o)
    J.append((u+'// as .fx_ 00e7281c\n',(ty,o)))
gmk.Y='fx_'
R=ev(J,out='hp/jp1',top=5); o=sorted(R,key=lambda r:(r[1],r[0])); print(o[:6])
