# sqd.py ADDR[,ADDR] [N] [-c]: differing lines (N of them) of our Squirrel function against the original; -c with context
import pickle,sys,re; sys.path.insert(0,'tools')
from beam import *
from diff import instructions, objdump
S='/tmp/claude-0/s/551377546439/scratchpad/'; import os; LIB=os.environ.get('LIB'); T,R_,_=pickle.load(open(S+(f'lib_{LIB}.pkl' if LIB else 'sqc.pkl'),'rb')); out,ext=pickle.load(open(S+(f'libm_{LIB}.pkl' if LIB else 'sqm.pkl'),'rb')); F_=load_functions()
nm={v[0]:k for k,v in out.items()}; nm.update({v:k for k,v in ext.items()}); N=int(sys.argv[2]) if len(sys.argv)>2 else 40
def key(x):
    x=re.sub(r'(?<=\(r2\)).*','',re.sub(r'^(lwz|lfs|lfd|addi)( \w+,)-?\w+\(r2\)',r'\1\2TOC(r2)',x)); return 'nop' if x=='ld r2,40(r1)' else re.sub(r'(^b\w*[+-]? (?:cr\d,)?)(?:0x)?[0-9a-f]+(?: .*)?$',r'\1',x)
for A in sys.argv[1].split(','):
    a=int(A,16); f,v=next((k,v) for k,v in out.items() if v[0]==a); Path('build/try/sq.o').write_bytes(R_[v[3]])
    d=objdump(['-dr','build/try/sq.o'])
    tx=lambda l:[re.sub(r'\s+',' ',re.sub(r'f{12}(?=[0-9a-f]{4}\b)','',x[1].split('#')[0])).strip() for x in l]
    ob=Object(R_[v[3]]); sec,st,sz=next(x[1:] for x in ob.functions() if x[0]==f)
    raw=re.search(rf'^[0-9a-f]+ <{re.escape(f)}>:\n(.*?)(?:\n\n|\Z)',d,re.S|re.M).group(1); us=tx(instructions(raw))
    rel={(o-st)//4:x for o,t,x in ob.relocations.get(sec,[]) if st<=o<st+sz and t==10}
    th=tx(instructions(objdump(['-D',f'--start-address={a:#x}',f'--stop-address={a+F_[a]:#x}','orig/EBOOT.elf'])))
    U=[u.split('<')[0]+(' '+rel[i] if i in rel else '') for i,u in enumerate(us)]
    H=[re.sub(r'^bl 0x([0-9a-f]+)',lambda m:'bl '+m[1]+' '+nm.get(int(m[1],16),'?'),t) for t in th]
    print('==',A,f,v[2]); n=0
    for op,i1,i2,j1,j2 in SequenceMatcher(None,[key(x) for x in th],[key(x) for x in us],autojunk=False).get_opcodes():
        if op=='equal':
            if '-c' in sys.argv: print('    ...',i2-i1,'|',H[i2-1])
            continue
        for i in range(max(i2-i1,j2-j1)):
            n+=1
            if n<=N: print(f'  {i1+i:4} {(H[i1+i] if i1+i<i2 else "")[:44]:44}| {(U[j1+i] if j1+i<j2 else "")[:60]}')
    print('  lines',n)
