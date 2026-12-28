import sys; sys.argv=['x','1']
import fv; from fv import *; from concurrent.futures import ThreadPoolExecutor
T=bat.target('00bf0c84'); K=[('A','-','-','A',('w','yy','-'),'-','nx','ref','rq','ref','v','l','rgn','-'),('b2','m4','-','-',('-','-','-'),'-','n2','ref','rq','u32','v','rr','gnr','-')]
J=[(v,k) for v in V84 for k in K]; 
def g(j):
    v,k=j; VT['00bf0c84']=V84[v]; s=None
    s=src3(k[:10],lambda s:s); s=rp(s,('typedef u32 resource_ref;',V84[v]),*IP[k[10]],*SV[k[11]],*SO[k[12]],*SL[k[13]])
    r=compf('00bd4e7c',J.index(j)+700,s,['-O2']); return None if r=='x' else (bat.sc(T,r[1]),len(r[1]),v,k[0])
with ThreadPoolExecutor(4) as ex: Z=sorted(z for z in ex.map(g,J) if z)
print(len(Z),Z[:12]); print([z for z in Z if z[2] in('bf','i','set','seta','self')])
