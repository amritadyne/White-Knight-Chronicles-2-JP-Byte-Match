import sys,re; sys.path.insert(0,'build/heron'); from nsc import *
s=open('build/heron/uk/000d25e0.cpp').read()
o='if ((a & 1) != (b & 1) || f) {'; assert o in s
for f in ['if (f || (a & 1) != (b & 1)) {','if (f != 0 || (a & 1) != (b & 1)) {','if (!((a & 1) == (b & 1) && !f)) {','if (((a ^ b) & 1) || f) {','if (((a & 1) - (b & 1)) || f) {']: print(ns(s.replace(o,f)),f)
for t in ('u32 f','bool f','u8 f','s64 f','void* f','const int f'): print(ns(s.replace('int f)',t+')')),t)
print(ns(re.sub(r'\|\| f\)','|| f != 0)',s)))
