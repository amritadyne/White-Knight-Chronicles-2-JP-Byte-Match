"""bat.py: score many variants of one function fast (many per translation unit). score(addr, [src...]) -> [score]; climb MODULE ADDR SIG secs"""
import os,re,sys,subprocess,difflib,random,time,importlib,threading
from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']; B='tools/ppu-gcc/'
def tls(L):
    # local-exec TLS: lwz rX,N(r2) .. add rY,rX,r13 (unrelaxed) and addis rX,r13,0 .. addi rY,rX,-28xxx (relaxed by the original linker) read the same
    L=[list(x) for x in L]
    for i,(a,t) in enumerate(L):
        t0=re.sub(r'\s*[#<].*','',t).strip()
        m=re.match(r'add r(\d+),r(\d+),r13$',t0)
        if m:
            L[i][1]='addi r%s,r%s,TLS'%(m[1],m[2])
            for j in range(i-1,-1,-1):
                if re.match(r'lwz r%s,-?\w+\(r2\)'%m[2],L[j][1]): L[j][1]='addis r%s,r13,0'%m[2]; break
        elif re.match(r'addi r\d+,r\d+,-2[78]\d\d\d$',t0): L[i][1]=t0[:t0.rindex(',')]+',TLS'
        elif re.match(r'addi r\d+,(r\d+),0$',t0) and any(re.match(r'addis %s,r13,0'%re.match(r'addi r\d+,(r\d+),0$',t0)[1],x[1]) for x in L[:i]): L[i][1]=t0[:t0.rindex(',')]+',TLS'
    return [tuple(x) for x in L]
def norm(L,start=None):
    L=tls(L)
    L=[(a,re.sub(r'\s*[#<].*','',t).strip()) for a,t in L]
    # L: [(addr,text)] -> [str] with nops dropped, branch targets as indices
    K=[(a,t) for a,t in L if t.split()[0] not in('nop',)]
    K=[(a,t) for a,t in K if not re.match(r'(ld|std) r2,40\(r1\)$',t) or t.startswith('std')]
    idx={}; j=0
    for a,t in L:
        idx[a]=j
        if (a,t) in K[j:j+1]: j+=1
    out=[]
    for a,t in K:
        t=re.sub(r'\s*[#<].*','',t).strip(); t=re.sub(r'-?\w+\(r2\)','X(r2)',t); t=re.sub(r'^(addi r\d+,r2,)-?\d+$',r'\1TOC',t)
        m=re.match(r'(b\w*[+-]?)( cr\d,| )(0x)?([0-9a-f]+)$',t)
        if m and not t.startswith('bl '):
            x=int(m[4],16); t=m[1]+m[2]+('>'+re.sub(r'(\bb\w*[+-]?( cr\d,| )).*',r'\1',re.sub(r'-?\w+\(r2\)','X(r2)',K[idx[x]][1])) if x in idx and x!=a and idx[x]<len(K) else 'EXT')
        elif t.startswith('bl '): t='bl'
        out.append(t)
    return out

def dump(f,a=None,b=None):
    c=[B+'bin/ppu-lv2-objdump','-d','--no-show-raw-insn']
    if a is not None: c+=['--start-address=%#x'%a,'--stop-address=%#x'%b]
    return subprocess.run(c+[f],capture_output=True,text=True).stdout
def parse(txt):
    L=[]
    for l in txt.splitlines():
        m=re.match(r'\s*([0-9a-f]+):\s+(\S.*)',l)
        if m: L.append((int(m[1],16),re.sub(r'\s+',' ',m[2].strip())))
    return L
_t={}
def target(addr):
    if addr not in _t:
        from common import load_functions
        fs=load_functions(); a=int(addr,16); n=None
        for x in (fs.values() if isinstance(fs,dict) else fs):
            v=x if isinstance(x,(tuple,list)) else (x,)
            if v[0]==a: n=v[1]; break
        if n is None and isinstance(fs,dict) and a in fs: n=fs[a] if isinstance(fs[a],int) else fs[a][0]
        _t[addr]=norm(parse(dump('orig/EBOOT.elf',a,a+n)))
    return _t[addr]
def sc(T,O):
    d=0
    for tag,i,j,k,l in difflib.SequenceMatcher(None,T,O,autojunk=False).get_opcodes():
        if tag!='equal': d+=(j-i)+(l-k)
    return d
PRE='extern "C" void stub_any();\n#include "wkc2.h"\n#include <ppu_intrinsics.h>\n#define likely(x) __builtin_expect(!!(x), 1)\n#define unlikely(x) __builtin_expect(!!(x), 0)\ninline void* operator new(__SIZE_TYPE__, void* p) { return p; }\n'
def wrap(i,s):
    s=re.sub(r'(?m)^// as .*$','',s); df=[l for l in re.findall(r'(?m)^\s*(#define (?:.*\\\n)*.*)$',s) if not re.match(r'#define (un)?likely\(',l)]; s=re.sub(r'(?m)^\s*#(?:.*\\\n)*.*$','',s)
    s=re.sub(r'(?m)^(static )?inline void\* operator new\([^)]*\)( throw\(\))? *\{[^}]*\}','',s)
    s=re.sub(r'(?m)^__asm__\(.*$','',s); s=s.replace('extern "C" void stub_any();','')
    p=re.split(r'("(?:[^"\\\n]|\\.)*")',s)
    for q in range(0,len(p),2): p[q]=re.sub(r'\b((?:fn|lbl)_\w+)\b',r'\1_v%d'%i,p[q])
    vr=lambda x:re.sub(r'\b((?:fn|lbl)_\w+)\b',r'\1_v%d'%i,x)
    return ''.join(vr(l)+'\n' for l in df)+'namespace n%d {\n%s\n}\n'%(i,''.join(p))+''.join('#undef %s\n'%re.match(r'#define (\w+)',l)[1] for l in df)
def want(s):
    m=re.findall(r'(?m)^// as \.(\S+)',s)
    return m[-1] if m and m[-1]!='_Z1f' else '_Z1f'
def which(sym,W):
    q=re.match(r'\.(\w+)_v(\d+)$',sym)
    if q: return int(q[2]) if W.get(int(q[2]))==q[1] or q[1]==CUR[0] else None
    q=re.match(r'\._ZN(K?)(\d+)n',sym)
    if not q: return None
    e=q.end()-1+int(q[2]); i=int(sym[q.end():e]); r=sym[e:]; w=W.get(i,'')
    if w.startswith('_Z1f'): return i if r.startswith('1fE') else None
    w=re.sub(r'^_ZNK?','',w); g=re.match(r'((?:\d+[A-Za-z_]\w*?)*?)E',w)
    # member: compare up to the parameter list (substitutions differ), then the parameter count is not checked
    k=re.match(r'(.*?E)',w); k=k[1] if k else w
    return i if r.startswith(k) else None
_k=[0]; CUR=['']
def comp(L,fl):
    "L: [(i,src)] -> {i: instr list}"
    _k[0]+=1; b='build/try/bat_%d_%d_%d'%(os.getpid(),threading.get_ident()%99991,_k[0])
    open(b+'.cpp','w').write(PRE+''.join(wrap(i,s) for i,s in L))
    r=subprocess.run([B+'bin/ppu-lv2-g++','-B'+B+'libexec/gcc/ppu-lv2/4.1.1/','-B'+B+'bin/ppu-lv2-','-Iinclude']+fl+['-c','-o',b+'.o',b+'.cpp'],capture_output=True,text=True)
    D={}
    if r.returncode:
        os.unlink(b+'.cpp')
        if len(L)==1: comp.err=r.stderr[:600]; return {}
        h=len(L)//2; D=comp(L[:h],fl); D.update(comp(L[h:],fl)); return D
    cur=None; A={}; W={i:want(s) for i,s in L}
    for l in dump(b+'.o').splitlines():
        m=re.match(r'[0-9a-f]+ <(.*)>:$',l)
        if m: cur=which(m[1],W); continue
        if cur is not None: A.setdefault(cur,[]).append(l)
    for i,t in A.items(): D[i]=norm(parse('\n'.join(t)))
    os.unlink(b+'.cpp'); os.unlink(b+'.o'); return D
def score(addr,srcs,n=30,w=4,fl=None):
    if n>1 and any(re.search(r'(?m)(?:^|[;}])\s*(?!extern|return|goto)\w+ g_[0-9a-f]{8}_(?:\[\w*\])?\s*(?:=\s*\{|;)',s) for s in srcs[:400:7]+srcs[-1:]): n=1
    CUR[0]='fn_'+addr; fl=fl or (["-O2","-fno-optimize-sibling-calls"] if "00ae0000"<=addr<"00ae8300" else None) or os.environ.get('FL','-O2').split(); T=target(addr); I=list(enumerate(srcs)); D={}
    with ThreadPoolExecutor(w) as p:
        for d in p.map(lambda c:comp(c,fl),[I[k:k+n] for k in range(0,len(I),n)]): D.update(d)
    return [sc(T,D[i]) if i in D else 999 for i in range(len(srcs))],D
def show(addr,O,n=1500): print(';'.join(list(difflib.unified_diff(target(addr),O,n=2,lineterm=''))[2:])[:n])
def sweep_(addr,srcs,n=1500):
    r,D=score(addr,srcs); o=sorted(range(len(r)),key=lambda i:r[i]); print(addr,[(r[i],i) for i in o[:10]],len(r))
    if r[o[0]]<999: show(addr,D[o[0]],n)
    else: print(getattr(comp,'err',''))
    return r,o
def climb(mod,addr,sig,T):
    from ga import G
    import mab; m=importlib.import_module(mod); t=time.time(); pop=[]; seen=set(); k=0; W=int(os.environ.get('W','4'))
    while time.time()-t<T:
        L=[]
        for _ in range(4000):
            if len(L)>=30*W: break
            if len(pop)<12 or random.random()<.04: g=[]
            else:
                g=list(random.choice(pop[:12])[1])
                if random.random()<.25: o=random.choice(pop[:12])[1]; c=random.randrange(len(g)); g=g[:c]+list(o[c:])
                for _ in range(random.choice([1,1,1,2,2,3,5])): g[random.randrange(len(g))]=random.randrange(12)
            x=G(g); s=m.gen(x)
            if s in seen: continue
            seen.add(s); L.append((x.n,s))
        if not L: break
        k+=len(L); r,D=score(addr,[s for _,s in L],w=W)
        pop+=[(a,g,s) for a,(g,s) in zip(r,L) if a<999]; pop.sort(key=lambda x:x[0]); pop=pop[:40]
        if pop:
            open('%s/keep/bat_%s.cpp'%(S,addr),'w').write(pop[0][2])
            if pop[0][0]==0: break
    print(addr,[x[0] for x in pop[:8]],k)
    if pop: r,D=score(addr,[pop[0][2]]); show(addr,D[0]); 
    if pop and pop[0][0]==0: verify(addr,sig,[x[2] for x in pop if x[0]==0][:4])
def verify(addr,sig,srcs):
    import mab; from par import par
    mab.F.clear()
    for s in srcs: mab.C(addr,sig,s)
    par(addr,mab.F[addr],4)
if __name__=='__main__': climb(sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]))
