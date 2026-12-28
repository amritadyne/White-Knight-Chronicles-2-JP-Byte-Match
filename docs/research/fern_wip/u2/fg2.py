import sys; AR9=sys.argv[1:]; sys.argv=['x','1']
import fg; from fg import *
CUR[0]=AR9[0]
ST=[('b5', 'i9', 'nc', '-', ('w', 'gk', 'k'), '-', 'n2', 'ref', 'kv', 'val', 'r', 'rr', 'gnr', '-', 'r', '1', 'w3m'),('b1','i9','nc','-',('-','g','-'),'-','a','ref','kv','val','r','l','gnr','-','r','1','g'),('b1','m3','-','-',('y','yy','k'),'-','n2','ref','kv','val','r','rr','gnr','-','r','1','w3'),('b5','i9','nc','-',('y','yy','k'),'-','n2','ref','kv','val','r','rr','gnr','-','r','1','w3'),('A','m2','nc','A',('y','g','-'),'-','a','-','rq','val','r','rr','gnr','-','r','1','w'),('A','r','nn','A',('y','yy','-'),'-','a','-','-','val','v','-','gnr','-','r','1','w3')]
P0=[x for x in ST if x[0]=='A']; ST+=[(*x[:1],u,*x[2:4],f,*x[5:]) for x in P0 for u in UPF for f in (('y','yy','-'),('y','g','-'),('-','g','-'))][:240]
climb5(AR9[0],'00bd4e7c',grow_src,AXG,ST,float(AR9[1]),seed=int(AR9[2]))
