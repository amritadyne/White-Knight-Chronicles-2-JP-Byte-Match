import subprocess,itertools,os
F="-O3 -fno-strict-aliasing -fno-exceptions -fno-section-anchors".split()
L='vec_ld(0, (const float*)&o.%s)'; best=[]
st={'t':'vec_st(%s, 0, (float*)&%s);','m':'%s2.v = %s;'}
for lo in itertools.permutations('abc'):
  for so in (('a','b','c'),('c','b','a')):
    for ty in ('const float','float','V4'):
      body=' '.join('V4 %s_ = vec_ld(0, (const %s*)&o.%s);'%(x,'V4' if ty=='V4' else 'float',x) for x in lo)+' '+' '.join('vec_st(%s_, 0, (%s*)&%s);'%(x,'V4' if ty=='V4' else 'float',x) for x in so)
      if ty=='const float': body=body.replace('(const float*)&o.','&o.v').replace('&o.v','(const float*)&o.')
      for dn in (0,1):
        s='''#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct V_00c897d8 { V4 v; V_00c897d8() {} V_00c897d8(const V_00c897d8& o) { vec_st(vec_ld(0, (const float*)&o), 0, (float*)this); } };
struct Mx_00c897d8 { V_00c897d8 a, b, c; Mx_00c897d8(const Mx_00c897d8& o) { %s } };
extern Mx_00c897d8 g_014328d0; extern V_00c897d8 g_014328c0;
%s
// as ._Z41__static_initialization_and_destruction_0ii 00c897d8
'''%(body,'\n'.join(['V_00c897d8 g_015571c0(g_014328c0);','Mx_00c897d8 g_015571d0(g_014328d0);'][::1 if not dn else -1]))
        open('build/try/hk3_00c897d8.cpp','w').write(s)
        r=subprocess.run(['python3','tools/try.py','build/try/hk3_00c897d8.cpp']+F,capture_output=True,text=True).stdout.split('\n')[0]
        best.append((r,lo,so,ty,dn))
        if 'MATCH' in r: print(r); raise SystemExit
best.sort(); print(best[-3:])
