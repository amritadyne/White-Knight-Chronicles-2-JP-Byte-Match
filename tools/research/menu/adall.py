# adall.py OUT FILE...: index sums through an inline helper ad(i, F), by the operand order of the listing
import sys,re,os; sys.path.insert(0,'tools/research/menu'); import vary, addfix, pad, subprocess
from concurrent.futures import ThreadPoolExecutor
D='static inline u32 ad(u32 i, u32 c) { return i + c; }\n'
def want(a):
    r=subprocess.run(['bash','tools/research/menu/listing.sh',a],capture_output=True,text=True).stdout.split('\n'); W=[]
    for n,l in enumerate(r):
        if re.search(r'\bbl fn_(00048e64|00bc8c70)\b',l):
            q=None
            for y in re.split(';',';'.join(r[n+1:n+14])):
                m=re.search(r'\badd r\d+,(r\d+),(r\d+)',y)
                if m and 'r3' in (m[1],m[2]): q=1 if m[1]=='r3' else 0; break
                if re.search(r'\bbl ',y): break
            W.append(q)
    return W
def ins(s):
    h=re.search(r'(?m)^(extern "C" )?\w+\*? fn_(@A|\w{8})\((?=[^;]*\{)',s[s.index('//BODY'):]); k=s.index('//BODY')+h.start(); return s[:k]+D+s[k:]
def forms(s,a):
    S=addfix.sums(s); W=want(a); R=[]
    if not S: return R
    addfix.FORM[:]=[lambda c,i:'(int)%s + %s'%(i,c),lambda c,i:'(u32)((char*)%s + %s)'%(c,i),lambda c,i:'%s + IX(%s)'%(c,i),lambda c,i:'%s + %s'%(c,i),lambda c,i:'(u32)%s + %s'%(i,c),lambda c,i:'ad(%s, %s)'%(i,c),lambda c,i:'ad(%s, %s)'%(c,i)]
    K=[k for k in range(len(S)) if S[k]]
    R.append(('adA',{k:5 for k in K})); R.append(('adB',{k:6 for k in K}))
    if len(W)==len(S):
        for n,x,y in (('ad0',5,None),('ad1',5,1),('ad2',5,6),('ad3',5,3),('ad4',6,5)):
            R.append((n,{k:(x if W[k]==0 else y) for k in K if W[k]==0 or W[k]==1 and y is not None}))
    return [(n,ins(addfix.build(s,S,st))) for n,st in R if st]
def run(f):
    s=vary.resolve(open(f).read()); a=re.search(r'// for: (\w+)',s)[1]; z0=z=vary.score(s)[0]; b=s; k=[]
    if z<9 and 'ad(u32 i' not in s:
        for n,t in forms(s,a):
            q=vary.score(t)[0]
            if q<z: z,b,k=q,t,[n]
            if z==0: break
    if 0<z<9:
        for n,t in [(n,t) for n,t in pad.forms(b) if n in('bm','bm+b','bool')]:
            q=vary.score(t)[0]
            if q<z: z,b=q,t; k.append(n)
            if z==0: break
    if z<z0:
        o='build/try/ti/done/' if z==0 else sys.argv[1]+'/'; os.makedirs(o,exist_ok=True); open(o+a+'.cpp','w').write(b)
    return a,z0,z,'+'.join(k)
def g(f):
    try: r=run(f)
    except Exception as e: r=(f,repr(e)[:80],'')
    print(*r,flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,sys.argv[2:]))
