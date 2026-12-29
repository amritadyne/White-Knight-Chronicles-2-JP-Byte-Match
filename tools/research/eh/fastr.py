"""fast.py: scores templates in worker processes that stay loaded (tpl.py starts anew each time: 0.3 of its 0.4 s).
  out = fast.run(text, diff=False)   what tpl.py [-d] prints for that template
  fast.lift(addr)                    tools/lift_try.py, skipped when the draft exists already"""
import os,sys,io,re,subprocess,contextlib,threading,time
J=int(os.environ.get('J','3')); GXX='tools/ppu-gcc'; T=None
def _init():
    global T
    sys.path[:0]=['tools','tools/research']; av=sys.argv; sys.argv=['tpl.py']; import tpl; sys.argv=av; T=tpl
    old=tpl.compile_texts; root=str(tpl.ROOT)
    import glob; g=[p for p in glob.glob(root+'/tools/ppu-gcc/bin/*g++')][0]; b=os.path.dirname(g)
    d='%s/build/fast_%d'%(root,os.getpid()); os.makedirs(d,exist_ok=True); n=[0]
    pre=os.path.basename(g)[:-3]
    def ct(texts,flags):
        if len(texts)>8: return old(texts,flags)
        r={}
        for k,t in texts.items():
            p=d+'/a.cpp'; q=d+'/a.o'; open(p,'w',encoding='utf-8',newline='\n').write(t)
            if os.path.exists(q): os.remove(q)
            x=subprocess.run([g,'-B%s/libexec/gcc/ppu-lv2/4.1.1/'%os.path.dirname(b),'-B%s/%s'%(b,pre),*flags,'-I'+root+'/include','-c',p,'-o',q],capture_output=True,text=True,errors='replace')
            r[k]=open(q,'rb').read() if x.returncode==0 and os.path.exists(q) else (x.stderr or 'no object')
        return r
    tpl.compile_texts=ct; tpl.D_=d; sys.path.insert(0,root+'/tools/research/eh'); import fastr_patch; fastr_patch.patch(tpl)
def _run(s,diff):
    p='%s/t.cpp'%T.D_; open(p,'w').write(s); f=io.StringIO()
    with contextlib.redirect_stdout(f):
        try:
            if diff and diff!='h':
                P=T.Path
                T.one(p,[p])
                t=f.getvalue()
                if '0/1 match' in t:
                    src=open(p).read(); m=re.search(r'^// flags: (.*)$',src,re.M); a=int(re.search(r'// for: (\w+)',src)[1],16)
                    h,b=src.split('//BODY\n'); vs=T.expand(re.sub(r'^// for: .*\n','',h,flags=re.M)+'//BODY\n'+b)
                    if len(vs)==1:
                        x=T.subst(vs[0].replace('//BODY\n',''),a); o=T.compile_texts({0:x},m[1].split())[0]
                        q=T.D_+'/d.o'; open(q,'wb').write(o); T.show(q,T.score(T.Object(o),a,T.aliases(x))[6],a)
            else: T.one(p,[p])
        except Exception as e: print(' error',repr(e)[:200])
    if diff=='h':
        import hashlib; q=T.D_+'/a.o'
        return f.getvalue()+'\nHASH '+(hashlib.md5(open(q,'rb').read()).hexdigest() if os.path.exists(q) else 'none')
    return f.getvalue()
import json,queue,atexit
class W:
    def __init__(w): w.p=subprocess.Popen([sys.executable,os.path.abspath(__file__),'--serve'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    def ask(w,x): w.p.stdin.write(json.dumps(x)+'\n'); w.p.stdin.flush(); l=w.p.stdout.readline(); return json.loads(l)
Q=queue.Queue(); made=[0]; lk=threading.Lock()
def run(s,diff=False):
    with lk:
        if Q.empty() and made[0]<J: made[0]+=1; Q.put(W())
    w=Q.get()
    try: r=w.ask([s,diff])
    except Exception as e: w=W(); r=' error worker '+repr(e)[:80]
    Q.put(w); return r
def lift(a):
    if not os.path.exists('build/try/f_%s.cpp'%a): subprocess.run([sys.executable,'tools/lift_try.py',a],capture_output=True)
if __name__=='__main__' and '--serve' in sys.argv:
    out=sys.stdout; sys.stdout=sys.stderr; _init()
    import shutil
    for l in sys.stdin:
        s,d=json.loads(l); out.write(json.dumps(_run(s,d))+'\n'); out.flush()
    shutil.rmtree(T.D_,ignore_errors=True)
