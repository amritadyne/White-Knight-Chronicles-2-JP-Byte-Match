G=$PWD/tools/ppu-gcc/bin/ppu-lv2-g++
f(){ $G -Iinclude "$@" -c build/try/ke/n_base.cpp -o $S/dmp/x.o 2>/dev/null; python3 - "$*" <<'P'
import sys,os
from randperm import *
import randperm as R_
from common import *
o=Original();a=0xe896cc;n=load_functions()[a]
ob=Object(open(os.environ['S']+'/dmp/x.o','rb').read()) if 1 else 0
for nn,sec,st,sz in ob.functions():
    if nn=='.fn_00e896cc':
        s=R_.score(ob.section_bytes(sec)[st:st+sz],o.read(a,n),reloc_masks(ob,sec,st,sz)); print(sys.argv[1],0 if s[2] else s[0])
P
}
f -O2 -fno-strict-aliasing
f -O2 -maltivec -mabi=altivec -fno-strict-aliasing
f -O2 -maltivec -fno-strict-aliasing
f -O2 -mabi=altivec -fno-strict-aliasing
