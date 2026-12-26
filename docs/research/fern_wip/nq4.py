import nq3; from nq3 import *
hd2=nl(hd+' li2(p);',3,'u32'); hd2=hd2[:-len(' li2(p);')] if hd2.endswith(' li2(p);') else hd2
F.clear(); random.seed(int(os.environ.get('SEED','1'))); OO=[]
while len(OO)<170:
    q=['mx','cv','eq','port']
    if random.random()<.6: q=['mx','s','cv','eq','port']
    elif random.random()<.6: q=['mx','cv','s','eq','port']
    else: q.insert(random.randrange(5),'s')
    q.insert(random.randrange(len(q)+1),'n')
    if random.random()<.5: q.append('f')
    else: q.insert(random.randrange(len(q)+1),'f')
    r=random.random(); v=['st','a','b','c']
    if r<.4: q=v+q
    elif r<.7: q=q+v
    elif r<.85: i=random.randrange(len(q)); q=q[:i]+v+q[i:]
    else:
        i=sorted(random.choices(range(len(q)+1),k=4),reverse=True)
        for x,k in zip(reversed(v),i): q.insert(k,x)
    o=' '.join(q)
    if o not in OO: OO.append(o); C('00b76218','P1RjP2Sp',hd2+' '.join(base[x] for x in q)+' return 0; }')
if __name__=='__main__':
  r=par('00b76218',F['00b76218'],40); t=[(x[0],int(x[2][-7:-4])-900) for x in r if '@' not in str(x[2]) and int(x[2][-7:-4])>=900]
  t=[(x[0],int(re.search(r'_(\d+)\.cpp',x[2])[1])-900) for x in r]
  for a_,b_ in t[:9]:
    if b_>=0: print(a_,OO[b_])
