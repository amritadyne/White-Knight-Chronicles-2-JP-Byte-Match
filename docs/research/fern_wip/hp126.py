from h69 import *
import re
b=open('build/try/ke/s92.cpp').read(); T={}
u0='R* list = M->list;   R* p = &list[lo]; R* q = p + 1; for (int i = lo + 1; hi >= i; i++)'; d0='R* list = M->list;   R* p = &list[hi]; R* q = p - 1; int j = hi; while (--j >= lo)'
assert u0 in b and d0 in b
A=['R* p = &M->list[lo];','R* p = (R*)(lo * 92 + (u32)M->list);','R* list = M->list; R* p = (R*)(lo * 92 + (u32)list);','int s = lo; R* p = &M->list[s];','int s = lo; R* list = M->list; R* p = &list[s];','int k = lo * 92; R* p = (R*)(k + (u32)M->list);','u32 k = lo * 92; R* list = M->list; R* p = (R*)(k + (u32)list);','R* p = &at(lo);','int s = lo; R* p = &at(s);']
U=['int i = SS + 1; COND; i++']
for (i,a),sv_,(c,cd),(j,d),(w,wr),(h,hh) in itertools.product(enumerate(A),(0,1),enumerate(['i <= hi','hi >= i']),enumerate(['int j = hi; while (--j >= lo)','for (int j = hi - 1; j >= lo; j--)','for (int j = hi - 1; lo <= j; j--)','int e = lo; for (int j = hi - 1; j >= e; j--)','int e = lo; for (int j = hi - 1; e <= j; j--)']),enumerate((0,1)),enumerate(('--hi;','hi--;'))):
    ss='s' if 'int s' in a else 'lo'
    if sv_ and ss=='s': ss='lo'
    elif sv_: continue
    x=b.replace(u0,f'{a} R* q = p + 1; for (int i = {ss} + 1; {cd}; i++)').replace(d0,f'R* p = &M->list[hi]; R* q = p - 1; {d}').replace('--hi;',hh)
    if not wr: x=x.replace('static inline bool sort_it() {','int fn_00462968() {') ; x=re.sub(r'\nint fn_00462968\(\) \{ return sort_it\(\); \}','',x) if 0 else x
    T[f'{i}{sv_}{c}{j}{w}{h}']=x if wr else re.sub(r'int fn_00462968\(\) \{ return sort_it\(\); \}','',x).replace('int fn_00462968() { G*','extern "C" int fn_00462968() { G*')
T={k:v.replace('noinline)) bool stub','noinline, pure)) bool stub') for k,v in T.items()}
r=sorted(E3(0x462968,T)); print([(x[0],x[1]) for x in r[:5]],len(r)); 
sv(0x462968,T,4)
d={}
for x in r: d.setdefault(x[1][:2],x)
print({k:(v[0],v[1]) for k,v in d.items()})
for k in ('300110','200010'): open(f'build/try/ke/s_{k}.cpp','w').write(T[k])
open('build/try/ke/s_best.cpp','w').write(T['000010'])
