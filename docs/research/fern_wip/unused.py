import sys,struct,collections; sys.path.insert(0,'tools'); from common import *
F=load_functions();o=Original();m={int(l[:8],16) for l in open('/home/user/land/build/check_base3.log') if 'MATCH' in l}
R=[]
for a,z in sorted(F.items()):
    if z%4 or z<32: continue
    w=struct.unpack(f'>{z//4}I',o.read(a,z)); sv={}
    for i,x in enumerate(w[:40]):
        if x>>26==62 and x&3==0 and (x>>16&31)==1 and (x>>21&31)>=14: sv.setdefault(x>>21&31,x&0xffff)
    for r,d in sv.items():
        use=[x for x in w if not((x>>26 in(62,58)) and (x>>21&31)==r and (x>>16&31)==1 and x&0xfffc==d)]
        def refs(x):
            op=x>>26
            if op in(18,16,19): return False
            if op in(63,59,4): return False
            f=[x>>16&31]+([x>>21&31] if op not in(48,49,50,51,52,53,54,55,10,11) else [])
            if op==31: f+=[x>>11&31]
            return r in f
        if not any(map(refs,use)): R.append((a,z,r)); break
print(len(R),'matched',sum(a in m for a,_,_ in R),'game',sum(a<0xbd0000 for a,_,_ in R)); 
print('matched ex',' '.join('%08x:%d'%(a,z) for a,z,r in R if a in m)[:600])
print('small',' '.join('%08x:%d'%(a,z) for a,z,r in sorted(R,key=lambda x:x[1]) if a not in m and a<0xbd0000)[:900])
