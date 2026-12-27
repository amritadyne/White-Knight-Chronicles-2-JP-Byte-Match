from alt import *
s=src('00aa7214'); V=[]
m=re.search(r's64 z = (.*?); (\*q0|p\[)',s); E=m[1]
for x in ('s64 z = m; z |= %s;'%E.replace('| (m)',''),'s64 z = %s; z |= m;'%E.replace('| (m)',''),'s64 z = %s; z = m | z;'%E.replace('| (m)',''),'u64 z = m | (u64)(%s);'%E.replace('| (m)',''),'s64 y = %s; s64 z = (m) | y;'%E.replace('| (m)','')):
  V.append(s.replace('s64 z = %s;'%E,x)); V.append(V[-1].replace('s64 k = GM','u64 k = GM').replace('((k >> i)','(((s64)k >> i)'))
  V.append(V[-2].replace('OM(d, 6, k); }','OM(d, 6, (u64)k); }'))
print(E); run('00aa7214',V,400)
