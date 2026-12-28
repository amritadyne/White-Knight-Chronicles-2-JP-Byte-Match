import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n936 import *; from spn import spn
if __name__=='__main__':
  for k in ('iuuu3','g1','g2','h2','h4'): print(k,spn(tr(W,Z[k]),(464,468)))
  for k in ('f','f8','d'): print('X'+k,spn(tr(W,X[k]),(464,468)))
