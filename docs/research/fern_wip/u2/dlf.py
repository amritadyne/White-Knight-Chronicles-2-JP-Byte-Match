# compile the dlmalloc file and score every function
import sys,os,re,bat,subprocess
S=os.environ['S']
def run(p=sys.argv.pop(),fl=['-O2']):
    B=bat.B; r=subprocess.run([B+'bin/ppu-lv2-gcc','-Iinclude']+fl+['-c','-o',S+'/dl_ffi/dl%d.o'%os.getpid(),p],capture_output=True,text=True)
    if r.returncode: print('\n'.join([l for l in r.stderr.split('\n') if 'error' in l][:12])); return {}
    F={};cur=None
    for l in bat.dump(S+'/dl_ffi/dl%d.o'%os.getpid()).splitlines():
        m=re.match(r'[0-9a-f]+ <(.*)>:$',l)
        if m: cur=m[1]; F[cur]=[]; continue
        if cur: F[cur].append(l)
    return {k[4:]:bat.norm(bat.parse('\n'.join(v))) for k,v in F.items() if k.startswith('.fn_')}
if __name__=='__main__':
    F=run(); W=set(sys.argv[2:]); w=int(sys.argv[1]) if len(sys.argv)>1 else 300
    for a in sorted(F):
        if a[:4]!='00b9' and a[:4]!='00ba': continue
        T=bat.target(a); s=bat.sc(T,F[a]); print(a,len(T),len(F[a]),s)
        if a in W: bat.show(a,F[a],w)
