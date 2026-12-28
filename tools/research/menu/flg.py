# flg.py: compiler flags the original's files are known to use, one more or one less; a single if as a switch with one case; call results as class pointers
import re
from loops import bal
from tailm import split
F='-fno-strict-aliasing -fno-tree-sink -fno-tree-ter -fno-tree-dominator-opts -fno-ivopts -fno-schedule-insns -fno-reorder-blocks -fno-loop-optimize -fno-tree-dce -fno-tree-ch -fno-tree-copyrename -fno-tree-pre -fno-gcse -fexceptions -fno-if-conversion'.split()
def forms(s,z=1):
    R=[]; m=re.search(r'// flags: (.*)',s); cur=m[1].split()
    if z<.2 or re.search(r'\b(for|while|do)\b',s):
        for f in F if z<.2 else ('-fno-loop-optimize','-fno-tree-loop-optimize'):
            n=[x for x in cur if x!=f] if f in cur else cur+[f]
            R.append(('fl_'+f[5:],s[:m.start(1)]+' '.join(n)+s[m.end(1):]))
    pre,b,post,decl=split(s); c=0
    for m in re.finditer(r'\bif \(',b):
        if c>=8: break
        e=bal(b,m.end()-1); C=b[m.end():e]
        q=re.fullmatch(r'(.+) (==|!=) (-?\d+|\(int\)\(-?\d+\))',C)
        if not q or '&&' in C or '||' in C or q[1].count('(')!=q[1].count(')') or b[e+1:e+3]!=' {': continue
        k=bal(b,e+2) if False else None
        d=0;i=e+2
        while True:
            if b[i]=='{': d+=1
            elif b[i]=='}':
                d-=1
                if d==0: break
            i+=1
        A=b[e+3:i]; j=i+1; B=''
        if b.startswith(' else {',j):
            i=j+6;d=0
            while True:
                if b[i]=='{': d+=1
                elif b[i]=='}':
                    d-=1
                    if d==0: break
                i+=1
            B=b[j+7:i]; j=i+1
        if re.search(r'\bbreak;|\bcontinue;',A+B): continue
        K=re.search(r'-?\d+',q[3])[0]; X=q[1]
        X='(int)(%s)'%X; c+=1
        one,two=(A,B) if q[2]=='==' else (B,A)
        t=re.search(r'\breturn\b[^;]*; $',A)
        if two.strip(): sw='switch (%s) { case %s: %s break; default: %s break; }'%(X,K,one,two)
        else: sw='switch (%s) { case %s: %s break; }'%(X,K,one)
        R.append(('sw_%d'%c,pre+b[:m.start()]+sw+b[j:]+post))
        if q[2]=='!=' and t and not B: # the rest of the block is the case
            d=0;i=j
            while i<len(b):
                if b[i]=='{': d+=1
                elif b[i]=='}':
                    if d==0: break
                    d-=1
                i+=1
            rest=b[j:i]
            if rest.strip() and not re.search(r'\bbreak;|\bcontinue;',rest): R.append(('sx_%d'%c,pre+b[:m.start()]+'switch (%s) { case %s: %s break; default: %s }'%(X,K,rest,A)+b[i:]+post))
    # call results
    L=list(dict.fromkeys(re.findall(r'\b(\w+) = (?:\((?:char|void)\*\))?\(?((?:fn|stub)_\w{8})\(',b)))
    for v,f in L[:6]:
        if not re.search(r'\b(char|void)\* %s;'%v,b): continue
        x=re.sub(r'\b(?:char|void)\* %s;'%v,'struct TC* %s;'%v,b); x=re.sub(r'\b%s = \((?:char|void)\*\)'%v,'%s = '%v,x)
        p=re.sub(r'\b(?:void|char)\* (__attribute__\(\(noinline\)\) )?%s\('%f,lambda q:'struct TC* %s%s('%(q[1] or '',f),pre)
        g=re.search(r'%s\([^)]*\) \{ (?:void|char)\* r;'%f,p)
        if g: p=p.replace(g[0],re.sub(r'(?:void|char)\* r;','struct TC* r;',g[0]))
        if p==pre: continue
        x=re.sub(r'\b%s = (%s\()'%(v,f),r'%s = \1'%v,x); u=p.index('#include "wkc2.h"')+len('#include "wkc2.h"')+1
        R.append(('tc_'+v,p[:u]+'struct TC;\n'+p[u:]+x+post))
    return R
