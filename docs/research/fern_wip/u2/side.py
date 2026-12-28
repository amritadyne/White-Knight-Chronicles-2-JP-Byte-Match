import sys; D=sys.argv[1:]; sys.argv=['x','1']
import swd,bat
a,f,fn,i,n=D[0],D[1],D[2],int(D[3]),int(D[4]); T=bat.target(a); O=swd.compf(fn,1,open(f).read(),D[5:] or ['-O2'])[1]
for x,y in zip(T[i:i+n],O[i:i+n]): print('%-34s%s %s'%(x[:33],' ' if x==y else '|',y[:33]))
