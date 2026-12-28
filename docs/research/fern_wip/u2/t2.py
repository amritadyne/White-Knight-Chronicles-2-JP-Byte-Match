import sys; sys.argv=['x','1']
import tre,bat,os; from swd import *
for a,n in (('00be33b8',1),('00be2ed0',2)):
    for al in tre.AL:
        s=tre.mk('-',al,'c','din','').replace('Ref<1>','Ref<%d>'%n); r=compf('5eraseEP4Node',1,s,['-O2']); d=bat.sc(bat.target(a),r[1]); print(a,al,d,r[0])
        if d==0: open(S+'/qx_%s.cpp'%a,'w').write(s); break
