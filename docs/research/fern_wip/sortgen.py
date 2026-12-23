import pickle,struct,os; from h69 import *; from common import *
o=Original();FN=load_functions(); L=pickle.load(open(os.environ['S']+'/fam.pkl','rb')); fam=[v for v in L if 0x473158 in v][0]
b=open(os.environ['S']+'/ok2/00473158.cpp').read(); T={}; out=''
for a in fam:
    w=struct.unpack('>24I',o.read(a,96)); d=[x&0xffff for x in w if x>>26==32 and (x>>16&31)==9][:3]
    ok,l,n=d; s=b
    F=sorted([(ok,'Q* ok'),(l,'R* list'),(n,'int n')]); pos=0; g=''
    for of,x in F: g+=(f' char p_{pos:x}[{of-pos}];' if of>pos else '')+f' {x};'; pos=of+4
    s=re.sub(r'struct G \{.*?\};','struct G {'+g+' };',s).replace('fn_00473158',f'fn_{a:08x}')
    r=E3(a,{'x':s})[0]; print(f'{a:08x}',r[0]); 
    if r[0]==0: open(os.environ['S']+f'/hand/sort_{a:08x}.cpp','w').write(s)
