import sys; A_=sys.argv[1:]; sys.argv=['x','1']
import swd,bat,re,difflib
T=bat.target(A_[0]); O=swd.compf(A_[2],1,open(A_[1]).read(),['-O2'])[1]
n=lambda x: re.sub(r'\br([2-9]|[12]\d|3[01]|0)\b','R',x)
a=[n(x) for x in T]; b=[n(x) for x in O]
for t,i,j,k,l in difflib.SequenceMatcher(None,a,b,False).get_opcodes():
    if t!='equal': print(i,'|',' ; '.join(T[i:j])[:300],'|M|',' ; '.join(O[k:l])[:300])
