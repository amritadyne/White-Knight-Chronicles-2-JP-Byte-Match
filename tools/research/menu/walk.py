# walk.py: rewrites the lifter's -1 terminated table search as the source loop; prints score before/after
import re,glob,sys; sys.path.insert(0,'tools/research/menu'); import loops as rl
from concurrent.futures import ThreadPoolExecutor
def walk(s):
    n=0
    while True:
        m=re.search(r'if \((?:s16\()?(g_\w+)\.f_0\)? != -1\) \{(?= *(?:v\d+ = [^;]*; ?)+for \(;;\))',s)
        if not m: return s,n
        G=m[1]; k=m.end()-1; e=rl.bal(s,k,'{','}'); b=s[k+1:e]
        i=b.index('for (;;) {'); q=rl.bal(b,i+9,'{','}'); L=b[i+10:q]; tail=b[q+1:].strip()
        st=re.search(r'(s->a\d+) = (?:\(u16\)\()?(v\d+)\)?;(?: (return \w+;))?',L)
        c=re.findall(r'if \(\(?([^{}]*?)\)? == ([^{}]*?)\) \{',L)[:2]
        if not st or len(c)<2: return s,-1
        K=[]
        first=set(re.findall(r'(v\d+) = (?:\(int\)\()?s16\(%s\.f_0\)'%G,b))
        x=[t for t in c[0] if norm(t) not in first]; y=[t for t in c[1] if 'FIELD' not in t]
        if len(x)!=1 or len(y)!=1: return s,-1
        x,y=['(short)'+re.search(r'v\d+',t)[0] if re.search(r'v\d+',t) else t for t in (x[0],y[0])]
        new='for (TW* p = %s; p->a != -1; p++, i++) { int k = p->a; if (k == %s && p->b == %s) { %s = i; %s } }'%(G,x,y,st[1],st[3] or 'break;')
        el=re.match(r'\s*else \{([^{}]*)\}',s[e+1:]); z=e+1
        if el and el[1].strip()==tail: z+=el.end()
        elif tail or el: 
            if not(tail and not el): return s,-2
        s=s[:m.start()]+'{ int i = 0; '+new+' } '+tail+s[z:]
        s=re.sub(r'extern [^;]*\b%s\b[^;]*;'%G,('struct TW { short a, b; int c; }; ' if 'struct TW' not in s else '')+'extern "C" TW %s[];'%G,s); n+=1
def norm(t): return rl.norm(t)
if __name__=='__main__':
    import vary
    R=[]
    F=['build/menu/src/%s.cpp'%a for a in sys.argv[1:]] or [f for f in sorted(glob.glob('build/menu/src/*.cpp')) if re.search(r'if \(s16\(g_\w+\.f_0\) != -1\)',open(f).read())]
    def one(f):
        s=vary.resolve(open(f).read()); 
        try: t,n=walk(s)
        except Exception as e: return f[-12:-4],repr(e)[:60]
        if n<1: return f[-12:-4],'no',n
        a=vary.score(s)[0]; b=vary.score(t)[0]; open('build/menu/uh/'+f[-12:],'w').write(t); return f[-12:-4],a,b
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(one,F): print(*r)
