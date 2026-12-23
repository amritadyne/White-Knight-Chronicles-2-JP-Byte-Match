from h31 import *
T={}
for k,b in Z.items():
    T[k]=y2[:y2.index('void fn_00e896cc')]+'static inline vector float rc(vector float a, vector float b) { '+b.replace('M',mask).replace('O',one)+' }\n'+y2[y2.index('void fn_00e896cc'):]
for k in T: open(f'build/try/ke/q{k}.cpp','w').write(T[k])
