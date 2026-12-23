# functions of committed src/lift: re-lift with old (git main) and new lift.py, compile where the text differs
import sys,re,struct,collections,multiprocessing,subprocess,glob,os; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); sys.path.insert(0,'tools')
from pathlib import Path
import lab, lift, permute as P
from lift import file_text
from common import *
from check import compare, reloc_masks
import importlib.util
def init():
    lab.init()
    open('/tmp/lift_old.py','w').write(subprocess.run(['git','show','origin/main:tools/lift.py'],capture_output=True,text=True).stdout) if not os.path.exists('/tmp/lift_old.py') else 0
    global OLD,oar
    sp=importlib.util.spec_from_file_location('lift_old','/tmp/lift_old.py'); OLD=importlib.util.module_from_spec(sp); sp.loader.exec_module(OLD)
    oar=OLD.arity_finder(lab.W['o'],lab.W['F'])
def one(a):
    W=lab.W; w=struct.unpack(f'>{W["F"][a]//4}I',W['o'].read(a,W['F'][a]))
    def go(L,ar):
        try: r=L.lift(a,w,ar)
        except Exception as e: return 'EXC '+repr(e)[:80]
        return file_text([],r[2],[(a,r[0],r[1])]) if r else None
    x,y=go(OLD,oar),go(lift,W['ar'])
    return a,None if x==y else (x,y)
if __name__=='__main__':
    subprocess.run('git show origin/main:tools/lift.py > /tmp/lift_old.py',shell=True)
    A=sorted({int(m,16) for f in glob.glob('/home/user/land/src/lift/**/*.cpp',recursive=True) for m in re.findall(r'^\S.*?\bfn_([0-9a-f]{8})\(.*\{$',open(f).read(),re.M)})
    if len(sys.argv)>1: A=[a for i,a in enumerate(A) if i%int(sys.argv[1])==0]
    T={};n=collections.Counter(); o=Original(); F=load_functions()
    with multiprocessing.Pool(4,initializer=init) as p:
        for a,r in p.imap(one,A,chunksize=32):
            n['all']+=1
            if r: n['differ']+=1; T[Path(f'build/try/m/{a:08x}.cpp').resolve()]=r[1] or ''
            if r and (not r[1] or r[1].startswith('EXC')): print('%08x'%a,'no lift now',(r[1] or '')[:90])
    T={k:v for k,v in T.items() if v and not v.startswith('EXC')}
    for p,r in P.compile_texts(T,{p:P.flags_at(int(p.stem,16)) for p in T}).items():
        a=int(p.stem,16); ok=False
        if not isinstance(r,str):
            ob=Object(r)
            for nm,sec,st,sz in ob.functions():
                if nm==f'.fn_{a:08x}': ok=compare(ob.section_bytes(sec)[st:st+sz],o.read(a,F[a]),reloc_masks(ob,sec,st,sz))[0]>=100
        n['ok' if ok else 'LOST']+=1
        if not ok: print('%08x'%a,'lost',F[a])
    print(n)
