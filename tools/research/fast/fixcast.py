# fixcast.py FILES (p0_*.cpp): insert the casts a -fpermissive zero needs, verify 0, retag, save to gm/
import re,sys,os,subprocess,bat
S=os.environ['S']; sh=lambda c:subprocess.run(c,shell=True,capture_output=True,text=True).stdout.split()
G=sh("find -L tools/ppu-gcc -name 'ppu-lv2-g++'")[0]; B=sh("find -L tools/ppu-gcc -type d -name 4.1.1 -path '*libexec*'")[0]
def errs(s):
    open(S+'/fc.cpp','w').write(s); r=subprocess.run([G,'-B'+B+'/','-Iinclude','-O2','-S','-o','/dev/null',S+'/fc.cpp'],capture_output=True,text=True)
    return re.findall(r':(\d+): error: (.*)',r.stderr)
def fix(s):
    for _ in range(14):
        E=errs(s)
        if not E: return s
        done=False
        for ln,msg in E:
            m=re.search(r"invalid conversion from '(.*?)' to '(.*?)'",msg); 
            if not m and 'comparison between pointer and integer' not in msg and 'cannot convert' not in msg: continue
            m2=re.search(r"cannot convert '(.*?)' to '(.*?)'",msg); ty=(m or m2)[2] if (m or m2) else 'u32'
            ty={'unsigned int':'u32'}.get(ty,ty); ty=ty.replace('ua*','u32*') if ty!='ua' else 'u32'
            L=s.split('\n'); l=L[int(ln)-1]
            C=[(x.start(1),x.end(1)) for x in re.finditer(r'(?<![=!<>+\-|&*/])= ([^;={}][^;{}]*?)(?=;)',l)]+[(x.start(1),x.end(1)) for x in re.finditer(r'return ([^;]+)(?=;)',l)]+[(x.start(1),x.end(1)) for x in re.finditer(r'[(,] ?([\w.>\-]+)(?=[,)])',l)]+[(x.start(1),x.end(1)) for x in re.finditer(r'([\w.>\-]+)(?= [=!<>]=? )',l)]+[(x.start(1),x.end(1)) for x in re.finditer(r' [=!<>]=? ([\w.>\-]+)',l)]
            for a,b in C:
                e=l[a:b]; w='(%s)%s'%(ty,e if re.fullmatch(r'[\w.>\-]+(\([^()]*\))?',e) else '(%s)'%e)
                L2=L[:]; L2[int(ln)-1]=l[:a]+w+l[b:]; t='\n'.join(L2); E2=errs(t)
                if len(E2)<len(E): s=t; done=True; break
            if done: break
        if not done: return None
    return None
for p in sys.argv[1:]:
    s=open(p).read(); a=re.search(r'// as \S+ ([0-9a-f]{8})',s)[1]; hk=a>='00c70000'
    fl=['-O3','-fno-strict-aliasing','-fno-exceptions'] if hk else os.environ.get('FL','-O2').split()
    t=fix(s)
    if t is None: print(a,'NOFIX',errs(s)[:2]); continue
    r=bat.score(a,[t],fl=fl)[0][0]; print(a,r)
    if r==0:
        q=S+'/gm/%s_%s.cpp'%('hk3' if hk else ('o3' if '-O3' in os.environ.get('FL','') else 'u2'),a); open(q,'w').write(t); subprocess.run(['python3',S+'/retag.py',q])
