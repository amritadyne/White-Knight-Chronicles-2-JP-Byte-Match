import subprocess,os; S=os.environ['S']
H=open(S+'/reflh.txt').read().replace('fn_01057184','fn_00c92cd0')
F="-O2 -fno-strict-aliasing -fno-exceptions -fno-section-anchors".split()
def go(a,body,sym='._Z41__static_initialization_and_destruction_0ii',fl=F,d=1):
    f='build/try/hkr_%s.cpp'%a; open(f,'w').write(H.replace('stub_','stub_%s_'%a)+body+'// as %s %s\n'%(sym,a))
    r=subprocess.run(['python3','tools/try.py',f,'-d']+fl,capture_output=True,text=True); o=(r.stdout+r.stderr).split('\n'); print(o[0]); 
    if d and 'MATCH' not in o[0]: print('\n'.join(x[:115] for x in o[1:] if x[:1] in '~!' or 'rror' in x)[:3500])
