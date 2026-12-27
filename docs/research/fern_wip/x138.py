import os,random; S=os.environ['S']; exec(open(S+'/x137.py').read().split("for a in C:")[0]); random.seed(9)
prm=[(ct,bz,by,inl) for ct in ('','z','z2','i') for bz in (['o.m_49 = 0; o.m_50 = 0;','o.m_50 = 0; o.m_49 = 0;'] if not ct else ['']) for by in ('u8','hkBool','bool') for inl in (0,1)][12]
print(prm); ct,bz,by,inl=prm
for a,cur in [('00e8750c',[0,44,40,36,8,12,16,20,24,28,32,4,48]),('00d7cc68',[16,20,24,28,32,36,40,12,0,44,8,4,48])]:
    bs=99; O=[cur]
    for it in range(25):
        r,D=bat.score(a,[mk(a,o,bz,by,inl,ct) for o in O]); k=min(range(len(r)),key=lambda i:r[i])
        if r[k]<bs: bs=r[k]; cur=O[k]; dd=D.get(k); print(a,it,bs,cur,flush=True)
        if bs==0: break
        O=[]
        for _ in range(48):
            o=cur[:]
            for _ in range(random.choice([1,1,2,3])): x=o.pop(random.randrange(13)); o.insert(random.randrange(13),x)
            O.append(o)
    if bs==0: print(kp.keep(a,mk(a,cur,bz,by,inl,ct)))
    else: bat.show(a,dd,600)
