import re,itertools
from fx import *
s=re.sub(r'\n// as.*','',open('build/try/fx1_00ad3c88.cpp').read()); s=re.sub(r'^#include.*\n','',s,flags=re.M)
i=s.index('if (unlikely(path == 0))'); j=s.index('if (unlikely(d == 0))'); FF='return fail(t, o, o, 0x80010707);'
cs=['*(const u8*)path','(int)*(const u8*)path','(u32)*(const u8*)path','__builtin_strlen(path)','path[0]','(s64)*(const u8*)path','(u64)*(const u8*)path','__builtin_strcmp(path, "")']
zs=['%s == 0','!%s','(%s) == 0','(%s) <= 0','(%s) < 1','!((%s) > 0)','!((%s) >= 1)','((%s) - 1) < 0','((%s) == 0) == true','((%s) == 0) != 0','(int)((%s) == 0) > 0']
E=[]
for c in cs:
  for z in zs:
    z=z%c
    for t in ('if (__builtin_expect(path == 0, 0)) F if (__builtin_expect(@, 0)) F','if (__builtin_expect(path == 0 || @, 0)) F','if (__builtin_expect((long)(path == 0) | (long)(@), 0)) F','if (__builtin_expect(!path, 0) || __builtin_expect((int)(@), 0)) F','if (unlikely(path == 0)) F int e = @; if (e) F','if (unlikely(path == 0)) F if (unlikely(@)) F','if (path == 0 ? true : @) F','if (unlikely(path == 0 ? true : @)) F','if (!(path != 0 ? !(@) : false)) F'): E.append(t.replace('@',z).replace('F',FF)+' ')
L=[s[:i]+e+s[j:] for e in E]
# with the d test joined
L+=[s[:i]+x+s[s.index(';',j)+1:] for x in ['if (unlikely(path == 0) || unlikely(*(const u8*)path == 0) || unlikely(d == 0)) '+FF,'if (unlikely(path == 0 || *(const u8*)path == 0 || d == 0)) '+FF,'bool e = path == 0 || *(const u8*)path == 0 || d == 0; if (unlikely(e)) '+FF,'if (!likely(path && *(const u8*)path && d)) '+FF,'if (path && *(const u8*)path && d) ; else '+FF]]
print(len(L)); add('00ad3c88',L); run(100)
