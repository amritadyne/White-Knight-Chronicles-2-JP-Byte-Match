# dd.py A B: normalised diff of two targets
import bat,sys,difflib
A,B=bat.target(sys.argv[1]),bat.target(sys.argv[2])
for l in difflib.unified_diff(B,A,n=1,lineterm='',fromfile=sys.argv[2],tofile=sys.argv[1]): print(l,end='; ')
print()
