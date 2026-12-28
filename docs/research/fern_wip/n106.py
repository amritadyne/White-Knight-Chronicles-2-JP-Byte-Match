import os,sys; sys.path.insert(0,os.environ['S'])
from go import *
s=open(S+'/c463_4.cpp').read()
A=[l for l in s.split('\n') if 'void insert_index' in l][0]
ms=['u32 m = used.count;','int m = used.count;','const int m = used.count;','const u32 m = used.count;','u32 m = (int)used.count;','int m = (u32)used.count;','u32 m = used.count; int mi = m;','int mi = used.count; u32 m = mi;','int mi = used.count; int m = mi;']
cs=['(u32)i <= (u32)MM','i <= (u32)MM','(u32)(int)i <= (u32)MM','(u32)(int)i <= (u32)(int)MM','(u32)MM >= i','(u32)MM >= (u32)i','(u32)(int)MM >= (u32)i','le(i, MM)','lr(i, MM)','ge(MM, i)','!((u32)i > (u32)MM)','!((u32)MM < (u32)i)','i < (u32)MM + 1','(u32)i - 1 < (u32)MM','!lt(MM, i)','(size_t)i <= MM','(unsigned long)i <= (unsigned long)MM','k <= (u32)MM','(u32)MM >= k']
J=[]
for m in ms:
  for c in cs:
    for mm in (('m','mi') if 'mi =' in m else ('m',)):
      for tc in ('m != 0','m > 0','0 < m'):
       for gp in ('m >= pos','(u32)m >= pos','pos <= m'):
        a=A.replace('u32 m = used.count;',m).replace('m != 0',tc).replace('if (m >= pos)','if (%s)'%gp)
        a=re.sub(r'for \(u16 i = pos; [^;]*; i\+\+, t\+\+\) \{','for (u16 i = pos; %s; i++, t++) {'%c.replace('MM',mm),a)
        if c.startswith('k') or c.endswith('k'): a=a.replace('for (u16 i = pos;','u32 k; for (u16 i = pos; k = i,')
        h='static bool le(u32 a, u32 b) { return a <= b; } static bool lr(const u32& a, const u32& b) { return a <= b; } static bool ge(u32 a, u32 b) { return a >= b; } static bool lt(u32 a, u32 b) { return a < b; }\n'
        J.append((s.replace(A,h+a),(m,c,mm,tc,gp)))
random.seed(5); random.shuffle(J); J=J[:1150]
run('00c0463c','fn_00c0463c',J,['-O2'],6)
