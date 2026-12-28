from ins4 import *
def sh(k,s,n=0):
    r=compf('00bd4e7c',7000,'extern int '+','.join('q%d'%i for i in range(n+1))+';\n'+s,['-O2']); print('##',k,bat.sc(bat.target('00bd4e7c'),r[1]),len(r[1])); bat.show('00bd4e7c',r[1],99999)
import sys
