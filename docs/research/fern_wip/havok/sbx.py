"""sbs.py ADDR MANGLED [FILE] [LO HI]: side by side target | draft"""
import sys; from hv1 import *; import gmk
a,Y=sys.argv[1:3]; f=sys.argv[3] if len(sys.argv)>3 and sys.argv[3]!='-' else S+'/hp/so_%s.cpp'%a
s=open(f).read(); init(a,s); gmk.Y=Y; c=gmk.comp(Y,s,gmk.FL+__import__('os').environ.get('XF','').split()); t=gmk.TG
import collections; o=lambda L:collections.Counter(x.split()[0] for x in L if x.split())
A,B=o(t),o(c); print('ops only target',dict(A-B),'only ours',dict(B-A)); lo,hi=(int(x) for x in sys.argv[4:6]) if len(sys.argv)>5 else (0,400)
for i in range(lo,min(hi,max(len(t),len(c)))): 
  x=t[i] if i<len(t) else ''; y=c[i] if i<len(c) else ''; print('%3d %-26s%s %s'%(i,x[:25],' ' if x==y else '*',y[:30]))
