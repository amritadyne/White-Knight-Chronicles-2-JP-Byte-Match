# writes exact quicksorts as src files: qw.py OUTDIR  (reads qs_ADDR.cpp) 
import os,re,sys,glob,subprocess; S=os.environ['S']
import bat; from qs import comp
for f in sorted(glob.glob(S+'/qs_*.cpp')):
    a=f[-12:-4]; s=open(f).read()
    n=len(re.findall(r'extern int d\d+;',s)); s=re.sub(r'(extern int d\d+;)+\n?','@@',s)
    s=re.sub(r'\n// as .*','',s)
    for w in ('D','O','C5','cmpf','ff','hkBool','hkB2'): s=re.sub(r'\b%s\b'%w,'%s_%s'%(w,a),s)
    s=re.sub(r'void ff_%s\('%a,'extern "C" void stub_%s('%a,s)
    decl=''.join(('extern int '+', '.join('d%d'%k for k in range(i,min(n,i+24)))+';\n') for i in range(0,n,24))
    s=s.replace('@@','// The number of declarations decides which registers GCC gives the inlined copies.\n'+decl) if n else s
    s='// hkAlgorithm\'s recursive quicksort (public algorithm, shape found by experiment), inlined into itself.\n'+s
    r,o=comp(99,s); assert bat.sc(bat.target(a),o)==0,(a,bat.sc(bat.target(a),o)); s=s.rstrip('\n')+'\n// as %s %s\n'%(r,a)
    open(sys.argv[1]+'/hk3_%s.cpp'%a,'w').write(s); print(a,r,n)
syms=''.join(re.search(r'// as (\S+) (\w+)',open(f).read()).expand(r'\2 \1')+'\n' for f in sorted(glob.glob(sys.argv[1]+'/hk3_*.cpp')))
open(S+'/qsyms2.txt','w').write(syms)
