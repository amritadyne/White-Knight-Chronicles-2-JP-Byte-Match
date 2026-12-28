# dual.py ADDR FILE SYM FLAGS... : target and ours side by side with registers, only around differences incl. register names
import sys,bat; from swd import *
a,f,sy=sys.argv[1:4]; r=compf(sy,8800,open(f).read(),sys.argv[4:]); A=bat.target(a); B=r[1]
import difflib
for l in list(difflib.unified_diff(A,B,n=2,lineterm=''))[2:]: print(l)
