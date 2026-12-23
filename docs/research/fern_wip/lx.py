"""lx.py ADDR..: shared_tails of the lift, compact"""
import pickle,os,sys,re,forms
V=pickle.load(open(os.environ['S']+'/lifts.pkl','rb'))
for a in sys.argv[1:]:
    r=V.get(int(a,16))
    if not r: print(a,'none'); continue
    x=forms.shared_tails(r[0],r[1]); t=(x[0] if x else r)[1]
    t=re.sub(r'\((?:int|u32|void\*|u8|u16|short|unk_\w+\*)\)','',t).replace('    ',' '); t=re.sub(r'\n +(?:int|u32|void\*|u8|u16|float|unk_\S+) \w+;','',t); t=re.sub(rf'_{a}','',t)
    t=t.replace('(&g_0)->f_0','M'); t=re.sub(r'FIELD\((\w+), (\w+), (\d+)\)',r'\2->\3:\1',t); t=re.sub(r'\((\w+)\)',r'\1',t)
    for d in re.findall(r'^ *(v\d+) = \(?M\)?;$',t,re.M):
        if len(re.findall(rf'\b{d} = ',t))==1: t=re.sub(rf'\n *{d} = \(?M\)?;','',t); t=re.sub(rf'\b{d}\b','M',t)
    t=t.replace('fn_00041b4c','ival').replace('fn_00041bd0','fval').replace('fn_0037a39c','heap').replace('fn_00031c3c','alloc').replace('fn_00bc2f30','memset')
    t=re.sub(r'\n +\}(?=\n)','',t); print(a,re.sub(r'\n +\}','}',t.split('\n',1)[1]) if 0 else t)
