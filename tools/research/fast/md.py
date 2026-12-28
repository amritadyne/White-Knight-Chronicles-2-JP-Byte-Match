# md.py FN ADDR FILE [flags]: diff with register numbers masked, original text shown
import sys,re,difflib; A9=sys.argv[1:]; sys.argv=['x','1']
from swd import *
r=compf(A9[0],78,open(A9[2]).read(),A9[3:] or ['-O2']); T=bat.target(A9[1]); O=r[1]
m=lambda x:re.sub(r'\br\d+\b','r',x)
n=0
for t,a,b,c,d in difflib.SequenceMatcher(None,[m(x) for x in T],[m(x) for x in O],False).get_opcodes():
    if t!='equal': print('@%d'%a,'| T:',' ; '.join(T[a:b]),'| M:',' ; '.join(O[c:d]))
