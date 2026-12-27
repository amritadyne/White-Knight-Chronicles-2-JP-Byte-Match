# hunk.py FILE...: groups of differing lines, normalised (registers dropped), counted over the files
import sys,re,subprocess,collections
from concurrent.futures import ThreadPoolExecutor
def H(f):
    o=subprocess.run([sys.executable,'tools/research/tpl.py',f,'-d'],capture_output=True,text=True).stdout; R=[];cur=[]
    N=lambda x:re.sub(r'\br\d+','r',re.sub(r'-?\b\d+\b(?!\()','N',re.sub(r'-?\d+\((r\d+)\)',r'M',x))).strip()
    for l in o.split('\n'):
        if l.startswith('*'):
            m=re.match(r'\*\s*(\d*)\s?(.*?)\s*\|\s?(.*)$',l)
            if m: cur.append((N(m[2]),N(m[3])))
        elif cur: R.append(cur); cur=[]
    if cur: R.append(cur)
    return f,R
C=collections.Counter(); W=collections.defaultdict(set)
with ThreadPoolExecutor(2) as ex:
    for f,R in ex.map(H,sys.argv[1:]):
        a=f[-12:-4]
        for h in R:
            l=[x for x,_ in h if x]; r=[y for _,y in h if y]
            if l==r: k='REGS '+(' ; '.join(sorted(set(l)))[:50])
            elif sorted(l)==sorted(r): k='ORDER+REGS'
            else:
                dl=collections.Counter(l)-collections.Counter(r); dr=collections.Counter(r)-collections.Counter(l); k='-['+', '.join('%s%s'%(x,'' if n==1 else '*%d'%n) for x,n in sorted(dl.items())[:5])+'] +['+', '.join('%s%s'%(x,'' if n==1 else '*%d'%n) for x,n in sorted(dr.items())[:5])+']'
            C[k]+=1; W[k].add(a)
for k,n in sorted(C.items(),key=lambda t:-len(W[t[0]]))[:45]: print(len(W[k]),n,k[:150],' '.join(sorted(W[k])[:3]))
