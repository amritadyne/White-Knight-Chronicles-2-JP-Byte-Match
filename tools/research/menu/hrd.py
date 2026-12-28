# hrd.py: a member read more than once (or read late) is a local of the member's type, read right after its object is known or at the start of an enclosing block
import re
from loops import bal
from tailm import split
def reads(b):
    S={}
    for m in re.finditer(r'\bF(?:IELD|LD)\((\w+),',b):
        e=bal(b,b.index('(',m.start())); E=b[m.start():e+1]
        if re.match(r' = (?!=)',b[e+1:]) or re.search(r'\b(?:fn|stub)_\w{8}\(',E): continue
        S.setdefault((m[1],E),[]).append(m.start())
    for m in re.finditer(r'(?<![\w&>.])((?:\w+|\(&\w+\))(?:->\w+)+)\b(?!\(|\[|->)',b):
        if re.match(r' = (?!=)|\+\+|--| [-+|&^]= ',b[m.end():]): continue
        S.setdefault((None,m[1]),[]).append(m.start())
    return S
def forms(s):
    R=[]; pre,b,post,decl=split(s); c=0
    for (T,E),L in sorted(reads(b).items(),key=lambda t:(-len(t[1]),-len(t[0][1]))):
        if c>=12: break
        if T is None:
            f=re.search(r'->(\w+)$',E)[1]; q=re.search(r'\b(\w+\*?) %s;'%f,pre); T=q[1] if q else '__typeof__(%s)'%E
            if T=='FLT' or T.startswith('FLT'): continue
        elif len(L)<2: continue
        base=re.search(r'\b([tv]\d+)\b',E); w='he%d_'%c; pts=[]
        if base:
            d=[m for m in re.finditer(r'\b%s = [^;]*;'%base[1],b) if m.start()<L[0]]
            if d: pts.append(d[-1].end())
        # starts of the blocks around the first read
        dep=0;i=L[0]
        while i>0 and len(pts)<4:
            i-=1
            if b[i]=='}': dep+=1
            elif b[i]=='{':
                if dep==0: pts.append(i+1)
                else: dep-=1
        st=L[0]
        while st>0 and b[st-1] not in ';{}': st-=1
        if not re.match(r'\s*else|\s*for \(|\s*while',b[st:]): pts.append(st)
        c+=1
        for k,p in enumerate(dict.fromkeys(pts)):
            if base and p<(d[-1].end() if d else 0): continue
            tail=b[p:].replace(E+' = ','\x01')
            if '\x01' in tail or not E in tail: continue   # written later: not the same value
            R.append(('hr%d_%d'%(c,k),pre+b[:p]+' %s %s = %s;'%(T,w,E)+tail.replace(E,w)+post))
            if k==0 and T in ('u8','u16','s16','short','s8'): R.append(('hi%d_%d'%(c,k),pre+b[:p]+' int %s = %s;'%(w,E)+tail.replace(E,w)+post))
    return R
