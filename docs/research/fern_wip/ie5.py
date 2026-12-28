from ie2 import *; import sys
I=['@a1.en = false;','@a1.f4 = 0.01f;','@a1.f8 = 0.02f;','@a3.en = 1;','@a4.en = 2;','@a2.en = false;','@a2.i8 = 0.0f;','@a2.i4 = 0.0f;']+I1[:4]+['@a6.m_enabled = false;']
s,l=mvd('00e5c8e4',I,B1,secs=95,out='hp/ie5',key=lambda r:(r[1],r[0])); print(l); show(s,w=150); print(';'.join(k for k in O_(s) if not k.startswith(('std','ld'))))
