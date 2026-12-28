# lvec.py: float read from a stack vector filled by a call: vec_extract
import re
def forms(s):
    a=re.search(r'// for: (\w+)',s)[1]; m=re.search(r'struct unk_%s_l \{([^}]*)\}'%a,s); R=[]
    F=set(re.findall(r'\bfloat f_([0-9a-f]+);',m[1])) if m else set()
    if F:
        n=0
        def f(x):
            nonlocal n
            if x[1] not in F: return x[0]
            k=int(x[1],16); n+=1; return 'vec_extract(*(vector float*)((char*)&l + %d), %d)'%(k&~15,(k&15)//4)
        i=s.index('fn_@A('); t=s[:i]+re.sub(r'(?:\(&l\)->|\bl\.)f_([0-9a-f]+)\b(?! = )',f,s[i:])
        t=t.replace('struct unk_%s_l {'%a,'struct __attribute__((aligned(16))) unk_%s_l {'%a,1)
        if n: R.append(('lvec',t))
    return R
