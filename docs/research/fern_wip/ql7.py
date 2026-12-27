from ql6 import *
from rj import rand
o1['VT']=['void* a; void* b; void* c;','u32 a; u32 b; u32 c;','void* a; u32 b; u32 c;','void* a; u32 b; void* c;','void* a; int b; void* c;','u32 a; void* b; void* c;']
o1['VE']=['void* e;','u32 e;','int e;']
b0=dict({k:v[0] for k,v in o1.items()},VE='u32 e;')
rand(a,o1,g3,280,['VT','VE','VS','NE','VI','D','IF','FT','L','CP','OK'],b0)
