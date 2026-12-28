# addfix.py OUTDIR FILE...: sets the operand order of each `index + call` sum from the diff (forms: (int)i + F, (char*)F + i, F + IX(i))
import sys,re,os,subprocess; sys.path.insert(0,'tools/research/menu'); import vary
from loops import bal
from concurrent.futures import ThreadPoolExecutor
F=r'(?:fn_00048e64|fn_00bc8c70)\('
def sums(s):
    """[(start,end,call,index)] of every sum of an index call and a loop variable, in text order"""
    R=[]; p=s.index('fn_@A(') if 'fn_@A(' in s else 0
    for m in re.finditer(F,s):
        if m.start()<p or s[m.start()-1] in '*' : continue
        e=bal(s,m.end()-1)+1; c=s[m.start():e]
        a=re.search(r'((?:IX\((\w+)\)|(?:\((?:int|u32|s64)\))?([a-z]\w*)) \+ (?:\(char\*\)|\(u32\)|\(int\))?)$',s[:m.start()])
        b=re.match(r' \+ (?:IX\((\w+)\)|(?:\((?:int|u32|s64)\))?([a-z]\w*)\b(?!->|\())',s[e:])
        if a and not s[:m.start()].endswith('return '): R.append((a.start(),e,c,a[2] or a[3]))
        elif b:
            q=m.start()
            if s[q-7:q]=='(char*)': q-=7
            R.append((q,e+b.end(),c,b[1] or b[2]))
        else: R.append(None)
    return R
FORM=[lambda c,i:'(int)%s + %s'%(i,c),lambda c,i:'(u32)((char*)%s + %s)'%(c,i),lambda c,i:'%s + IX(%s)'%(c,i),lambda c,i:'%s + %s'%(c,i),lambda c,i:'(u32)%s + %s'%(i,c)]
def build(s,S,st):
    o=[];p=0
    for k,x in enumerate(S):
        if x is None or k not in st: continue
        if x[0]<p: continue
        o.append(s[p:x[0]]); o.append(FORM[st[k]](x[2],x[3])); p=x[1]
    o.append(s[p:]); return ''.join(o)
def diff(s,t):
    p='%s/a%s_%d.cpp'%(vary.D,re.search(r'// for: (\w+)',s)[1],t); open(p,'w').write(s)
    r=subprocess.run([sys.executable,'tools/research/tpl.py',p,'-d'],capture_output=True,text=True); return r.stdout
def bad(o):
    """ordinals of index calls whose following add differs only by order"""
    L=[]
    k=-1; seen=set(); W=[]
    for l in o.split('\n'):
        m=re.match(r'^[* ]\s*(\d*) (.{0,38}?)\s*\| ?(.*)$',l)
        if m: W.append((l[0]=='*',m[2].strip(),m[3].strip()))
    return W
def fix(f,out):
    s=vary.resolve(open(f).read()); a=re.search(r'// for: (\w+)',s)[1]
    S=sums(s); z0=z=vary.score(s)[0]
    if z>=9 or not S: return a,z,z
    # what the original wants, from the listing
    r=subprocess.run(['bash','tools/research/menu/listing.sh',a],capture_output=True,text=True).stdout.split('\n'); want=[]
    for n,l in enumerate(r):
        if re.search(r'\bbl fn_(00048e64|00bc8c70)\b',l):
            q=None
            for y in r[n+1:n+14]:
                m=re.search(r'\badd r\d+,(r\d+),(r\d+)',y)
                if m and 'r3' in (m[1],m[2]): q=1 if m[1]=='r3' else 0; break
                if re.search(r'\bbl ',y): break
            want.append(q)
    if len(want)!=len(S): return a,z,'calls %d %d'%(len(want),len(S))
    best=s; st={}
    cand=[{k:w for k,w in enumerate(want) if w is not None and S[k]},{k:0 for k,w in enumerate(want) if w==0 and S[k]},{k:(2 if w else 0) for k,w in enumerate(want) if w is not None and S[k]},{k:(3 if w else 0) for k,w in enumerate(want) if w is not None and S[k]},{k:(1 if w else 4) for k,w in enumerate(want) if w is not None and S[k]}]
    for c in cand:
        t=build(s,S,c); q=vary.score(t)[0]
        if q<z: z,best,st=q,t,c
        if z==0: break
    if z<z0:
        d=('build/try/ti/done/' if z==0 else out+'/'); os.makedirs(d,exist_ok=True); open(d+a+'.cpp','w').write(best)
    return a,z0,z
if __name__=='__main__':
    def g(f):
        try: r=fix(f,sys.argv[1])
        except Exception as e: r=(f,repr(e)[:80],'')
        print(*r,flush=True)
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,sys.argv[2:]))
