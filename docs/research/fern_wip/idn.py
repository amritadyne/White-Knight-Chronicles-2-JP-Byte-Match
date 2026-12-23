import struct,re
from common import *
from collections import Counter
o=Original();F=load_functions()
M=set(int(x,16) for x in re.findall(r'(?m)^([0-9a-f]{8}).*MATCH',open('/home/user/land/build/check_base7.log').read()))
import lift as L
U={b''.join(struct.pack('>f',1.0 if i==k else 0.0) for i in range(4)):'xyzw'[k] for k in range(4)}
def toc(a): 
    return L.toc_base(a) if hasattr(L,'toc_base') else None
print([n for n in dir(L) if 'toc' in n.lower()])
