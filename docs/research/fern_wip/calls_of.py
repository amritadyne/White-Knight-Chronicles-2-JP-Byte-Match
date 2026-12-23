# functions that call one of the given addresses: address, size, matched?
import sys,struct,os
sys.path.insert(0,'tools')
from common import load_functions,Original
O=Original();FS=load_functions(); M=set(open(os.environ['S']+'/m_now.txt').read().split()); T={int(x,16) for x in sys.argv[1:]}
for a,n in FS.items():
    if not 0xa00000<=a<0x1060000: continue
    w=struct.unpack('>%dI'%(n//4),O.read(a,n))
    c=[('%x'%t) for i,x in enumerate(w) if x>>26==18 and x&1 for d in [x&0x3fffffc] for t in [a+4*i+(d-0x4000000 if d&0x2000000 else d)] if t in T]
    if c: print('%08x'%a,n,'M' if '%08x'%a in M else '',*sorted(set(c)))
