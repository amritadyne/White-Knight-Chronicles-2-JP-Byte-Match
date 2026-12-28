import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n632; from n632 import *
flags=['-O2']; VAR=[]
n632.DT={'0':H2}
for l in 'bh':
  for p in '02':
    for c in '01':
      t,sy=mb(l,'u32','0',p,c); VAR.append((t,l+p+c))
