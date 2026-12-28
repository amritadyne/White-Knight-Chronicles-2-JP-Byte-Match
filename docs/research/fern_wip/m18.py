from k3 import *
import os
S=os.environ['S']
print('-----')
s=open(S+'/h_00c1691c.cpp').read(); i=s.index('struct Ar {'); j=s.index('template <class K>')
fs=[]
FH=['inline void fr(void* p, u32 n) { if (p && n) fn_00bc3490(p, n); }\n','inline void fr(void* p, u32 n) { if (p) if (n) fn_00bc3490(p, n); }\n','inline void fr(u32 n, void* p) { if (p && n) fn_00bc3490(p, n); }\n']
TX=['~Ar() { FR n = 0; p = 0; }','~Ar() { FR p = 0; n = 0; }','~Ar() { set(0, 0); } void set(char* q, u32 k) { FR n = k; p = q; }','~Ar() { u32 k = n; char* q = p; if (q && k) fn_00bc3490(q, k); n = 0; p = 0; }','~Ar() { char* q = p; u32 k = n; if (q && k) fn_00bc3490(q, k); n = 0; p = 0; }','~Ar() { u32 k = n; char* q = p; if (q && k) fn_00bc3490(q, k); p = 0; n = 0; }','~Ar() { set(0, 0); } void set(u32 k, char* q) { FR n = k; p = q; }','~Ar() { set(0, 0); } void set(u32 k, char* q) { FR p = q; n = k; }']
FRS=['fr(p, n);','if (p && n) fn_00bc3490(p, n);']
for h,t,f,ty in itertools.product(range(3),TX,FRS,('u32 n; char* p;','u32 n; union { char* p; u32 u; };','int n; char* p;')):
    ff=f if h<2 or 'fr(' not in f else 'fr(n, p);'
    fs.append(s[:i]+FH[h]+'struct Ar { %s %s };\n'%(ty,t.replace('FR',ff))+s[j:])
import sys
for i in (0,6,12,18,24,30,36): print(i, go('00c1691c',[fs[i]],D=14,sym='_ZN12obj_00c1691cD1Ev')[0])
r=go('00c1691c',fs,D=30,sym='_ZN12obj_00c1691cD1Ev')
if r[0]==0: open(S+'/q3/sg_00c1691c.cpp','w').write('// Destructor of an object with three owned buffers, a sized block and two interfaces.\n'+r[3])
