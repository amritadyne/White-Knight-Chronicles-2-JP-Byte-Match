import re
def block(lines,i):
    """end index of the block opened on line i"""
    d=0
    for j in range(i,len(lines)):
        d+=lines[j].count('{')-lines[j].count('}')
        if j>i and d<=0 or j==i and d==0: return j
    return None
def merged(c):
    L=c.split('\n'); out=[]
    for i,x in enumerate(L):
        m=re.fullmatch(r'( +)if \((.*)\) \{',x)
        if not m: continue
        e=block(L,i)
        if e is None or e+1>=len(L) or L[e]!=m[1]+'}': continue
        body=L[i+1:e]
        if not body or not re.match(r' +return\b',body[-1]) and True and not body[-1].strip().startswith('return'): continue
        # second definition(s): up to 6 lines, then the same body
        for n in range(1,7):
            k=e+1+n
            if k>=len(L): break
            defs=L[e+1:k]
            if any(re.search(r'[{}]|\breturn\b',y) for y in defs): break
            for cond2 in (True,False):
                if cond2:
                    m2=re.fullmatch(re.escape(m[1])+r'if \((.*)\) \{',L[k])
                    if not m2: continue
                    e2=block(L,k)
                    b2=L[k+1:e2]; rest=L[e2+1:]
                else:
                    b2=[y for y in L[k:k+len(body)]]; b2=[('    '+y) for y in b2]; rest=L[k+len(body):]; m2=None
                if len(b2)!=len(body): continue
                ta='\n'.join(body); tb='\n'.join(b2)
                va=[v for v in dict.fromkeys(re.findall(r'\b[tv]\d+\b',m[2]+'\n'+ta))]; vb=[v for v in dict.fromkeys(re.findall(r'\b[tv]\d+\b',((m2[1]+'\n') if m2 else '')+tb))]
                # renaming that makes them equal
                pa=re.split(r'\b([tv]\d+)\b',ta+('\n'+m[2] if m2 else '')); pb=re.split(r'\b([tv]\d+)\b',tb+('\n'+m2[1] if m2 else ''))
                if len(pa)!=len(pb): continue
                mp={}; ok=True
                for u,v in zip(pa,pb):
                    if u==v: continue
                    if not re.fullmatch(r'[tv]\d+',u) or not re.fullmatch(r'[tv]\d+',v) or mp.setdefault(v,u)!=u: ok=False; break
                if not ok: continue
                D=[re.sub(r'\b([tv]\d+)\b',lambda q:mp.get(q[1],q[1]),y) for y in defs]
                neg='!('+m[2]+')'
                for a_,b_ in ((') != (int)(0)',') == (int)(0)'),(') == (int)(0)',') != (int)(0)')):
                    if a_ in m[2] and m[2].count(a_)==1 and '&&' not in m[2] and '||' not in m[2]: neg=m[2].replace(a_,b_); break
                pad=m[1]
                if m2:
                    out.append('\n'.join(L[:i]+[f'{pad}if ({neg}) {{']+['    '+y for y in D]+[pad+'}',x]+body+[pad+'}']+rest))
                    # failure first
                    if len([y for y in rest if y.strip()])>=2 and re.match(r' +return\b',rest[0]):
                        out.append('\n'.join(L[:i]+[f'{pad}if ({neg}) {{']+['    '+y for y in D]+[f'{pad}    if ({neg}) {{','    '*2+rest[0].rstrip() if 0 else '    '+'    '+rest[0].strip().rjust(0) ,pad+'    }',pad+'}']+[y[4:] for y in body]+rest[1:]))
                else:
                    out.append('\n'.join(L[:i]+[f'{pad}if ({neg}) {{']+['    '+y for y in D]+[pad+'}']+[y[4:] for y in body]+rest))
    return list(dict.fromkeys(out))
