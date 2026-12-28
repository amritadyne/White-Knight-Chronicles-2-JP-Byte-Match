# stt.py STUB...: target of the linker stubs at 0x1056xxx/0x1057xxx
import sys,struct; from classgen import *
o=Original()
for a in sys.argv[1:]:
  a=int(a,16)
  for i in range(4):
    w=struct.unpack('>I',o.read(a+4*i,4))[0]
    if w>>26==18: d=w&0x3fffffc; d-=0x4000000 if d&0x2000000 else 0; print('%08x -> %08x'%(a,a+4*i+d)); break
