# dis.sh ADDR...: disassembly of the original
cd /home/user/White-Knight-Chronicles-2-JP-Byte-Match
for a in "$@"; do echo "== $a"; python3 - $a <<'P'
import sys,subprocess,tempfile; sys.path.insert(0,'tools'); from common import *
F=load_functions(); o=Original(); a=int(sys.argv[1],16); f=tempfile.NamedTemporaryFile(); f.write(o.read(a,F[a])); f.flush()
r=subprocess.run(['tools/ppu-gcc/bin/ppu-lv2-objdump','-D','-b','binary','-m','powerpc:common64','-EB','--adjust-vma=0x%x'%a,f.name],capture_output=True,text=True).stdout
for l in r.split('\n')[:]:
    q=l.split('\t')
    if len(q)>2: print(q[0].strip()[-5:-1],' '.join(q[2:])[:34])
P
done
