from sv import *
import sv
from h1269 import HU,TU,HB
def hd(hu='s',tu='u',fl='-O2'): return (HB%(HU[hu],TU[tu])).replace('// flags: -O2','// flags: '+fl).replace('extern "C" { u32 fn_00034a8c(); }','extern "C" { u32 fn_00034a8c(); void fn_00bc2f30(void*, int, u32); }')
S9='struct S { void* vt; void* data; };'
_h=hd
def hd(*a,**k): return _h(*a,**k)+S9+chr(10)
sv.H=hd()
