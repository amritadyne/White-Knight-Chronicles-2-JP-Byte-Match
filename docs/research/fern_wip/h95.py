from h69 import *
b=open('build/try/ke/0031ac30.cpp').read(); T={}
import re
LOOP='for (u32 e = first(); e; e = next(e)) { if (id == fn_00330e20((T*)e)) { if (k++ == n) return (T*)e; } } return 0;'
assert LOOP in b
hd=b[:b.index('inline T* find(')]; 
def mk(find,outer,extra=''): return hd+find+' };\nstruct A { char p[16]; L l; };\n'+extra+'extern "C" T* fn_0031ac30(A* a, int id, int n) { '+outer+' }\n'
Z='if (!id) return 0; '
T['kparam']=mk('inline T* find(int id, int n, int k) { '+Z+LOOP+' }','return a->l.find(id, n, 0);')
T['kfirst']=mk('inline T* find(int id, int k, int n) { '+Z+LOOP+' }','return a->l.find(id, 0, n);')
T['kref']=mk('inline T* find(int id, int n, int& k) { '+Z+LOOP+' }','int k = 0; return a->l.find(id, n, k);')
T['swap']=mk('inline T* find(int n, int id) { '+Z+'int k = 0; '+LOOP+' }','return a->l.find(n, id);')
T['direct']=mk('','L& l = a->l; '+Z+'int k = 0; '+LOOP.replace('first()','l.first()').replace('next(e)','l.next(e)'))
T['static']=mk('','return find(&a->l, id, n);','static inline T* find(L* l, int id, int n) { '+Z+'int k = 0; '+LOOP.replace('first()','l->first()').replace('next(e)','l->next(e)')+' }\n')
T['static2']=mk('','return find(a, id, n);','static inline T* find(A* a, int id, int n) { '+Z+'int k = 0; L& l = a->l; '+LOOP.replace('first()','l.first()').replace('next(e)','l.next(e)')+' }\n')
T['kdecl']=mk('inline T* find(int id, int n) { int k; '+Z+'k = 0; '+LOOP+' }','return a->l.find(id, n);')
T['kdecl2']=mk('inline T* find(int id, int n) { int k = 0; '+Z+LOOP+' }','return a->l.find(id, n);')
T['ncopy']=mk('inline T* find(int id, int n) { '+Z+'int k = 0; int m = n; '+LOOP.replace('== n','== m')+' }','return a->l.find(id, n);')
T['two']=mk('inline T* f2(int id, int n) { int k = 0; '+LOOP+' } inline T* find(int id, int n) { '+Z+'return f2(id, n); }','return a->l.find(id, n);')
T['down']=mk('inline T* find(int id, int n) { '+Z+'int k = 0; '+LOOP.replace('k++ == n','k++ - n == 0')+' }','return a->l.find(id, n);')
T['uns']=mk('inline T* find(int id, u32 n) { '+Z+'u32 k = 0; '+LOOP+' }','return a->l.find(id, n);')
T['uns2']=mk('inline T* find(int id, int n) { '+Z+'u32 k = 0; '+LOOP.replace('== n','== (u32)n')+' }','return a->l.find(id, n);')
T['uns3']=mk('inline T* find(int id, u32 n) { '+Z+'int k = 0; '+LOOP.replace('k++ ==','(u32)k++ ==')+' }','return a->l.find(id, n);')
sv(0x31ac30,T,14)
