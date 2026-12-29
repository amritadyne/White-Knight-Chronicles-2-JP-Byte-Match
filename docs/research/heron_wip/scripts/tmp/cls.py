import sys,re,os,collections; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu']
import fast
from multiprocessing import Pool
def f(l):
    z,p=l.split(); a=p[-12:-4]
    try: o=fast.run(open(p).read(),True)
    except Exception as e: return a,float(z),'err',''
    L=[];R=[]
    for x in o.split('\n'):
        if not x.startswith('*'): continue
        m=x[1:].split('|')
        if len(m)<2: continue
        l1=re.sub(r'^\s*\d+\s','',m[0]).strip(); r1=m[1].strip()
        if l1: L.append(l1)
        if r1: R.append(r1)
    st=lambda q:re.sub(r'\br\d+\b|\bf\d+\b|\bcr\d\b','R',q)
    if sorted(L)==sorted(R): k='order'
    elif sorted(map(st,L))==sorted(map(st,R)): k='regs'
    else:
        dl=collections.Counter(map(st,L))-collections.Counter(map(st,R)); dr=collections.Counter(map(st,R))-collections.Counter(map(st,L))
        k='-'+';'.join(sorted(dl.elements())[:3])+' +'+';'.join(sorted(dr.elements())[:3])
    return a,float(z),k,len(L)
S=set(); E=[]
for l in open('/tmp/claude-0/vn.lst'):
    if float(l.split()[0])>.09: break
    if l.split()[1][-12:] in S: continue
    S.add(l.split()[1][-12:]); E.append(l)
r=Pool(2).map(f,E)
c=collections.Counter(x[2] for x in r); print(len(r)); 
for k,n in c.most_common(25): print(n,k[:110],[x[0] for x in r if x[2]==k][:4])
import pickle; pickle.dump(r,open('/tmp/claude-0/cls.pkl','wb'))
