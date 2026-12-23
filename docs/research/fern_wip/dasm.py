import sys; from common import *; import subprocess,os,tempfile
o=Original(); F=load_functions()
for a in sys.argv[1:]:
    a=int(a,16); f=tempfile.mktemp(); open(f,'wb').write(o.read(a,F[a]))
    print('%08x'%a); print(subprocess.run(['tools/ppu-gcc/bin/ppu-lv2-objdump','-D','-b','binary','-m','powerpc:common64','-EB',f],capture_output=True,text=True).stdout.split('<.data>:\n')[1])
