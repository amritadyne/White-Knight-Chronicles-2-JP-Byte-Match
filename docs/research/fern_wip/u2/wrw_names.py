import re
def names(s):
    i=s.index('struct cache {'); L=[]
    for m in re.finditer(r'\n    (?:static )?[\w\*]+(?: \w+)*[ \*]+(\w+)\(([^)]*)\)(?: const)? \{',s):
        if m[1] not in L and len(re.findall(r'(?<!\w)%s\('%m[1],s))>1 and m[1] not in ('grow','reserve','insert') and not re.search(r'_\d$',m[1]): L.append(m[1])
    return L
