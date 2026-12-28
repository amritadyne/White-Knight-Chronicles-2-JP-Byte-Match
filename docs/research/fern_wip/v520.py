import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n520 import *; from dual_c import comp
for lp,zz in (('d','0'),('d','D'),('d','p')):
 for n in (0,40,80,160,300):
   t=base(lp,'a',zz).replace('int a = n.axis();','int a = n.axis(); '+'__asm__ volatile("");'*n)
   B=comp(SY3,t,HK); i=[j for j,l in enumerate(B) if l.startswith('mr r') and l.endswith(',r11')][0]; k=[j for j,l in enumerate(B) if l.startswith('vmaddfp')][0]
   print(lp,zz,n,len(B),'|'.join(B[i+2:i+52]),'###','|'.join(B[k-16:k+3]))
