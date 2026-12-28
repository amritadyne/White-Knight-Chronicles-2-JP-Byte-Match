import os,sys,re
S=os.environ['S'];sys.argv=['x']
from m51 import *
s=open(S+'/base430.cpp').read()
i=s.index('int zz0'); base0=s[:i]
V={'base':base0,
'junk':base0.replace('set(c); return 1; }','set(c); ff = (void*)((u32)cnt * 7 + 3); cnt = (void*)((u32)ff ^ 0x55); tag = tag * 9; ff = (void*)((u32)cnt * 7 + 3); cnt = (void*)((u32)ff ^ 0x55); tag = tag * 9; ff = (void*)((u32)cnt * 7 + 3); cnt = (void*)((u32)ff ^ 0x55); return 1; }',1),
'virt':base0.replace('int init(const Cfg* c) {','virtual int init(const Cfg* c) {',1),
'virt3':base0.replace('int init(const Cfg* c) {','virtual int init(const Cfg* c) {',1)+''.join('int zz%d(Pb* p, const Cfg* c) { return p->Pb::init(c); }\n'%j for j in range(3)),
'before':base0.replace('struct P : Pb',''.join('int zz%d(Pb* p, const Cfg* c) { return p->Pb::init(c); }\n'%j for j in range(3))+'struct P : Pb',1),
}
m=re.search(r'int init\(const Cfg\* c\) (\{.*?set\(c\); return 1; \})',base0)
V['out_inl_after']=base0.replace(m[0],'inline int init(const Cfg* c);',1)+'inline int Pb::init(const Cfg* c) '+m[1]+'\n'
V['out_after']=base0.replace(m[0],'int init(const Cfg* c);',1)+'int Pb::init(const Cfg* c) '+m[1]+'\n'
V['out_before']=base0.replace(m[0],'int init(const Cfg* c);',1).replace('struct P : Pb','int Pb::init(const Cfg* c) '+m[1]+'\nstruct P : Pb',1)
V['free']=base0.replace(m[0],'',1).replace('struct P : Pb','static int ini(Pb* q, const Cfg* c) '+m[1].replace('|| a)','|| q->a)').replace('a = (R','q->a = (R').replace('!a)','!q->a)').replace('set(c)','q->set(c)')+'\nstruct P : Pb',1).replace('Pb::init(c)','ini(this, c)')
if __name__=='__main__':
  for n,(k,x) in enumerate(V.items()):
    r=compf('fn_'+a,n,x,['-O2'])
    print(k,(bat.sc(T,r[1]),slots(r[1])) if r!='x' else ERR[-1][-200:])
