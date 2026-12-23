#!/bin/sh
# disassemble original function(s): dis.sh ADDR...
for a in "$@"; do python3 - $a <<'P'
import re,sys,subprocess; sys.path.insert(0,'tools')
from common import load_functions
from diff import instructions, objdump
a=int(sys.argv[1],16); s=load_functions()[a]
print('== %08x %d'%(a,s))
for i,(x,y) in enumerate(instructions(objdump(['-D',f'--start-address={a:#x}',f'--stop-address={a+s:#x}','orig/EBOOT.elf']))): print('%3d %s'%(i,re.sub(r'\s*#.*| <.*','',y)))
P
done
