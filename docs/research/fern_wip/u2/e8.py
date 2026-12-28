import sys; sys.argv=['x','1']
import fg; from fg import *
CUR[0]='00bef0f0'; T=bat.target('00bef0f0'); K=[('A','m2','nc','A',('y','g','-'),'-','a','-','rq','val','r','rr','gnr','-','r','1','w'),('A','r','nn','A',('y','yy','-'),'-','a','-','-','val','v','-','gnr','-','r','1','w3'),('b1','i9','nc','-',('-','g','-'),'-','a','ref','kv','val','r','l','gnr','-','r','1','g')]
for n,v in E8.items():
    VTG['00bef0f0']=v
    for i,k in enumerate(K):
        s=grow_src(k); r=compf('00bd4e7c',i,s,['-O2']) if s else 'n'; print(n,i,r if isinstance(r,str) else (bat.sc(T,r[1]),len(r[1])),famlib.ERR[-1][-200:] if r=='x' and i==0 else '')
