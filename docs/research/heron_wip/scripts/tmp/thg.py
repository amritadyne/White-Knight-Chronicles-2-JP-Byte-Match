# all throw() combinations: thg.py ADDR [names to vary...]
import sys,re
exec(open('build/heron/wt3.py').read())
ad=sys.argv[1]; b=rd(ad).replace(' throw()','')
j=b.rindex('extern "C"')
nzz=[];alts=[]
for m in re.finditer(r'\b(fn_[0-9a-f]{8})(\((?:[^()]|\([^()]*\))*\));',b[:j]):
    if m.group(1) not in b[j:]: continue
    if any(x[0]==m.group(0) for x in nzz): continue
    nzz.append((m.group(0),m.group(1)+m.group(2)))
if len(sys.argv)>2: nzz=[x for x in nzz if x[0][:11] in sys.argv[2:]]
for a,c in nzz: alts.append((a,[a,c+' throw();']))
print(len(nzz),[x[0][:11] for x in nzz])
W(ad,b,alts=alts,mx=600,th=0,show=20)
