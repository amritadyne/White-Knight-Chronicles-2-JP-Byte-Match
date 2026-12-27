import re
from fx import *
s=re.sub(r'\n// as.*','',open('build/try/fx1_00ad3c88.cpp').read()); s=re.sub(r'^#include.*\n','',s,flags=re.M)
i=s.index('if (unlikely(path == 0))'); j=s.index('if (unlikely(d == 0))'); print(s[i:j]); FF=re.search(r'return fail[^;]*;',s[i:j])[0]
c='*(const u8*)path'; L=[]
E=[]
for z in (c+' == 0','!'+c,c+' < 1',c+' != 0 ? false : true','!('+c+' != 0)'):
  for t in ('bool','int','u8','u32'):
    for h in ('%s e = path ? %s : true; ','%s e = path != 0 ? (%s) : 1; ','%s e = path == 0 ? true : (%s); ','%s e = true; if (path) e = %s; ','%s e = true; if (likely(path != 0)) e = %s; ','%s e = path == 0; if (!e) e = %s; ','%s e = path == 0 || %s; ','%s e = false; if (path == 0 || (%s)) e = true; ','%s e = unlikely(path == 0) || unlikely(%s); ','%s e = !(path && !(%s)); '):
      for u in ('unlikely(e)','e'): E.append(h%(t,z)+'if (%s) '%u+FF+' ')
for q in ('likely(path != 0 && %s)','likely(path != 0) && likely(%s)','path && %s','path && likely(%s)','likely(path != 0) && %s'):
  for z in (c,c+' != 0',c+' > 0','(bool)'+c,'!!'+c): E.append('if (!(%s)) '%(q%z)+FF+' '); E.append('bool e = %s; if (unlikely(!e)) '%(q%z)+FF+' ');E.append('bool e = %s; if (!e) '%(q%z)+FF+' ')
for e in E: L.append(s[:i]+e+s[j:])
print(len(L)); add('00ad3c88',L); run(100)
