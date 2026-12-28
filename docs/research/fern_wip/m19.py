from k3 import *
import os
S=os.environ['S']
print('-----')
s=open(S+'/h_00c1691c.cpp').read(); i=s.index('struct Ar {'); j=s.index('template <class K>')
fs=[]
for t,tp,w in itertools.product(('u32 y = b, x = a;','u32 y = b; const u32 x = a;','u32 y = b; void* x = a;'),('u32 a, b;','int a, b;','u32 a; char* b;'),('close(); } void close() { ','','c2(); } void c2() { close(); } void close() { ')):
  for st in ('b = 0; a = 0;','a = 0; b = 0;'):
    fs.append(s[:i]+'struct Ar { %s ~Ar() { %s%s if (y && x) fn_00bc3490((void*)y, (u32)x); %s } };\n'%(tp,w,t,st)+s[j:])
fs=[f.replace('u32 y = b;','void* y = b;').replace('u32 y = b,','char* y = b; u32').replace('(void*)y','y') if 'char* b' in f else f.replace('void* x','int x') for f in fs]
r=go('00c1691c',fs,D=30,sym='_ZN12obj_00c1691cD1Ev')
if r[0]==0: open(S+'/q3/sg_00c1691c.cpp','w').write('// Destructor of an object with three owned buffers, a sized block and two interfaces.\n'+r[3])
