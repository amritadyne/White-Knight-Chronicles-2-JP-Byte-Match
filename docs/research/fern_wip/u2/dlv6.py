from dlv import *
import sys
z=open(S+'/dl_ffi/dl.c').read(); k='void fn_00b9dac4(mspace msp, void* mem) {'
V=[z.replace(k,''.join('extern int d%d;'%q for q in range(n))+'\n'+k) for n in range(0,48)]
r=go('00b9dac4',V,300); print(sorted(set(x for x,_ in r)))
