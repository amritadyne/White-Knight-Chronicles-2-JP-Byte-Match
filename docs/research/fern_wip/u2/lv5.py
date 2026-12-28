from lv2 import *
s=src('00e61da4'); i=s.index('struct GD_L0'); j=s.index('struct GD : GD_L0'); h='hkFinishLoadedObjectFlag f'
b=s[:i]+s[j:].replace('GD_L0','CB'); V=[]
for n in (1,2,3,4):
    V.append(b.replace('struct GD : CB',''.join('struct L%d : %s { L%d(%s) : %s(f) {} };'%(k,'CB' if k==0 else 'L%d'%(k-1),k,h,'CB' if k==0 else 'L%d'%(k-1)) for k in range(n))+'struct GD : L%d'%(n-1)).replace(') : CB(f), m_12',') : L%d(f), m_12'%(n-1)))
print(bat.PRE[bat.PRE.index('struct hkReferencedObject')-300:][:900] if hasattr(bat,'PRE') and 'struct hkReferencedObject' in bat.PRE else s[:200])
r,D=bat.score('00e61da4',V,n=1,fl=FL); print(r)
print(' ; '.join(bat.target('00e61da4')))
for d in (D[0],D[1]): bat.show('00e61da4',d,900)
