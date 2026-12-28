import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from n892 import *
b=r_(s,*OPT['d'][1]); open(S+'/near_01040308_002.cpp','w').write(b)
EL="    else { gs.insert(e - p + 1, af, '0'); gs.insert(e - p, be, '0'); }"; assert EL in b
E1="    if ((e = mchr_01040308(p, pt[0], n)) == 0) gs.appendi(be, '0');\n"; assert E1 in b
J=[]
AF=['e - p + 1','(e - p) + 1','x_ + 1','e + 1 - p','&e[1] - p','(u32)(e - p) + 1']; BF=['e - p','x_','(u32)(e - p)','(int)(e - p)']
pre=['','u32 x_ = e - p; ','int x_ = e - p; ','const u32 x_ = e - p; ']
Bn=['be','(u32)be','be + 0','({ u32 n_ = be; n_; })','({ const u32& n_ = be; n_; })','(int)be']; An=['af','({ u32 n_ = af; n_; })','({ const u32& n_ = af; n_; })']
for q in pre:
  for a in AF:
    for c in BF:
      if ('x_' in a or 'x_' in c)!=bool(q): continue
      for m in Bn:
        for n in An: J.append((b.replace(EL,"    else { %sgs.insert(%s, %s, '0'); gs.insert(%s, %s, '0'); }"%(q,a,n,c,m)),'|'.join((q,a,n,c,m))))
import random; random.seed(int(sys.argv[1])); random.shuffle(J)
r=run(AP,YK,[(b,'0')]+J[:330],['-O2']); print([x[:2] for x in r][:6],len(J)); 
if r[0][0]<2: open(S+'/w_n4.cpp','w').write(([(b,'0')]+J)[r[0][2]][0])
