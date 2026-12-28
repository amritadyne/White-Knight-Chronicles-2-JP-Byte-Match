"""atk.py ADDR FILE: tries the ways to write W::at(i) const/non-const and col(i) (pm.py drafts)."""
from hv1 import *; import itertools
A0='inline float& at(int i) { return ((float*)&q)[i]; } inline const float& at(int i) const { return ((const float*)&q)[i]; }'
AT=[A0,'inline float& at(int i) { float* p = (float*)&q; p += i; return *p; } inline const float& at(int i) const { const float* p = (const float*)&q; p += i; return *p; }',
'inline float& at(int i) { float* const p = (float*)this; return p[i]; } inline const float& at(int i) const { const float* const p = (const float*)this; return p[i]; }',
'inline float& at(int i) { return *((float*)&q + i); } inline const float& at(int i) const { return *((const float*)&q + i); }',
'inline float& at(int i) { return ((UF*)&q)->f[i]; } inline const float& at(int i) const { return ((const UF*)&q)->f[i]; }',
'inline float& at(int i) { return *(float*)((char*)&q + i * 4); } inline const float& at(int i) const { return *(const float*)((const char*)&q + i * 4); }',
'inline float& at(int i) { return *(float*)((u32)&q + i * 4); } inline const float& at(int i) const { return *(const float*)((u32)&q + i * 4); }',
'inline float& at(int i) { float& x = ((float*)&q)[i]; return x; } inline const float& at(int i) const { const float& x = ((const float*)&q)[i]; return x; }',
'inline float& at(int i) { return ((float*)&q)[i]; } inline float at(int i) const { return ((const float*)&q)[i]; }',
'inline float& at(int i) { return ((float*)&q)[i]; } inline float at(int i) const { UF u; u.q = q; return u.f[i]; }']
CO={'(&a)[i]':['(&a)[i]','*(&a + i)','*((W*)this + i)','((W*)this)[i]'],'(&c0)[i]':['(&c0)[i]','*(&c0 + i)','*((W*)this + i)','((W*)this)[i]']}
if __name__=='__main__':
  a,f=sys.argv[1:3]; s=open(f).read(); init(a,s); assert A0 in s; J=[]
  for i,x in enumerate(AT):
    for k in range(4):
      t=s.replace(A0,x)
      for o,l in CO.items(): t=t.replace('{ return %s; }'%o,'{ return %s; }'%l[k] if k<2 else '{ return %s; }'%l[k])
      t=re.sub(r'(const W& col\(int i\) const \{ return [^}]*)\(W\*\)',r'\1(const W*)',t)
      J.append((t,(i,k)))
  ev(J,out='hp/atk_'+a,top=5); raw(open(S+'/hp/atk_%s.cpp'%a).read(),n=0,m=int(sys.argv[3]) if len(sys.argv)>3 else 40)
