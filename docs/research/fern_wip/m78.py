from k3 import *
import os
S=os.environ['S']
s=open(S+'/ty/00c238b0_089.cpp').read()
import re
s=s.replace('fn_00c238b0(','@(').replace('#include "wkc2.h"\n','').replace('// flags: -O2\n','')
fs=[]
X=['V','__builtin_expect(V, 1)','__builtin_expect(V, 0)','__builtin_expect(!!(V), 1)','__builtin_expect(!!(V), 0)']
for a,b,c,d in itertools.product(X,X,(0,1,2),(0,1)):
    x=s
    if d: x=re.sub(r'if \((!lt\([^{]*?\))\) \{',lambda m:'if ('+X[4].replace('V',m[1])+') {',x)
    x=x.replace('if (!s) break;',{0:'if (%s) break;'%a.replace('V','!s'),1:'if (%s) ; else break;'%a.replace('V','s'),2:'if (!%s) return 1;'%a.replace('V','s')}[c]).replace('while (s)','while (%s)'%b.replace('V','s'))
    fs.append(x)
r=G('00c238b0',fs,D=70,th=2)
