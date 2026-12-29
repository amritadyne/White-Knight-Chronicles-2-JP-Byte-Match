import re,inspect
from difflib import SequenceMatcher
def nn(t):
    t=re.sub(r'\bf(\d|1[0-3])\b','fV',re.sub(r'\bf(1[4-9]|2\d|3[01])\b','fS',t))
    return re.sub(r'\br(0|[3-9]|1[0-2])\b','rV',re.sub(r'\br(1[4-9]|2\d|3[01])\b','rS',t))
def patch(tpl):
    src=inspect.getsource(tpl.show); k="    for op, i, j, k, l in"; assert k in src
    src=src.replace(k,"    print('RAW',_raw(L,M)); L=[_nn(x) for x in L]; M=[_nn(x) for x in M]\n"+k,1)
    tpl.__dict__['_nn']=nn
    tpl.__dict__['_raw']=lambda L,M: sum(max(j-i,l-k) for op,i,j,k,l in SequenceMatcher(None,L,M,autojunk=False).get_opcodes() if op!='equal')
    exec(src,tpl.__dict__)
