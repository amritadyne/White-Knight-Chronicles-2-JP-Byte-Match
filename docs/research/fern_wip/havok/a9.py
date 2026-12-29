import re,subprocess
exec(open(__import__('os').environ['S']+'/a8.py').read().split("run('loop in Vm")[0])
def runf(n,cls,b,nm='_Z2bdjPK2WoijP2JqP3SemPv'):
  t=(s[:i]+cls+b+s[k:]).replace('._ZN2Vm2bdEPK2WoijP2JqP3SemPv','.'+nm); open('build/try/vv.cpp','w').write(t)
  r=subprocess.run('python3 $S/sbx.py 00f55ff8 %s build/try/vv.cpp > $S/t2 2>&1; grep -c "\\*" $S/t2; python3 $S/sbo.py | cut -c1-120 | head -5'%nm,shell=True,capture_output=True,text=True).stdout; print(n,r[:400].replace('\n',' | '))
C=C0+st+'\nstruct Vm : Vb { u16 nw; '+gx+'};\n'
f=lambda pre,gxo,vo:b.replace('int Vm::bd(','int bd(u32 th, ').replace('const int nj = nk;',pre+'const int nj = nk;').replace(' gx(',' %s->gx('%gxo).replace(CB,'bs(%s->v, '%vo)
V='((const Vm*)th)'; B='((const Vb*)th)'
runf('a',C,f('const Vb* const B1 = (const Vb*)th; ',V,'B1')); runf('b',C,f('const Vm* const V1 = (const Vm*)th; ','V1',B)); runf('c',C,f('const Vb* const B1 = (const Vb*)th; const Vm* const V1 = (const Vm*)th; ','V1','B1'))
