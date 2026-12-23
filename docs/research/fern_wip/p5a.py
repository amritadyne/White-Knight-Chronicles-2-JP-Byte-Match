import o4z; from o4z import *
OZ=dict(C); C.clear()
C['00fce0c8']=[]
for l,s in OZ['00fce0c8'][:4:1]:
  for k,x,y in (('a','t->d[i] != -1','(e = t->d[i]) != -1'),('b','t->d[i] != -1','i[t->d] != -1'),('c','t->d[i] != -1','t->d[i] != (int)0xffffffff'),('d','int* d;','u32* d;')):
    u=s.replace(x,y)
    if k=='a': u=u.replace('t->d[i] == a','e == a').replace('int i = a &','int e; int i = a &')
    if k=='d': u=u.replace('!= -1','!= 0xffffffff')
    C['00fce0c8'].append((l+k,u))
C['00fce0c8'].append(('g',re.sub(r'(for|while) \(.*?f:;','while (t->d[i] != -1) { if (a == t->d[i] && fn_01057644((const char*)k, (const char*)t->d[i + t->m + 1]) == 0) goto f; i = (i + 1) & t->m; } t->n++; f:;',OZ['00fce0c8'][0][1].split('extern "C" void fn_00fce0c8')[1]).join([OZ['00fce0c8'][0][1].split('extern "C" void fn_00fce0c8')[0]+'extern "C" void fn_00fce0c8',''])))
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' else HK)
    go(a,it,3,60)
