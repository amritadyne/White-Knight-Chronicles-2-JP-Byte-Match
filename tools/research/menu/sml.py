# sml.py: small steps: results kept in u8/u16, float zeros and bool stores in raw drafts, neighbouring stores swapped (near misses only)
import re
def forms(s,z=1):
    R=[]; i=s.index('fn_@A('); j=s.rindex('\n',0,i)+1; h,b=s[:j],s[j:]
    N=[]
    for v in dict.fromkeys(re.findall(r'\bint ([tv]\d+);',b)):
        us=len(re.findall(r'\b%s\b'%v,b))-1-len(re.findall(r'\b%s = '%v,b))
        for m,t in (('0xff','u8'),('0xffff','u16')):
            k=len(re.findall(r'\((?:\(u32\)\()?%s\)? & %s\)'%(v,m),b))
            if k and k==us:
                b1=re.sub(r'\bint %s;'%v,'%s %s;'%(t,v),b); N.append((v,t,b1)); R.append(('nw_%s'%v,h+b1))
                b2=re.sub(r'\((?:\(u32\)\()?%s\)? & %s\)'%(v,m),v,b); b2=re.sub(r'\bint %s;'%v,'u32 %s;'%v,b2); b2=re.sub(r'\b%s = ([^;]*);'%v,lambda x:'%s = (%s) & %s;'%(v,x[1],m),b2); R.append(('nm_%s'%v,h+b2))
    if len(N)>1:
        x=b
        for v,t,_ in N: x=re.sub(r'\bint %s;'%v,'%s %s;'%(t,v),x)
        R.append(('nw_all',h+x))
    Z=list(re.finditer(r'\bFIELD\(u32, ([^,;]+), (\d+)\) = (?:\(u32\)\()?0\)?;',b))
    for m in Z[:8]: R.append(('rz%s'%m[2],h+b[:m.start()]+'FIELD(float, %s, %s) = 0.0f;'%(m[1],m[2])+b[m.end():]))
    if len(Z)>1: R.append(('rzall',h+re.sub(r'\bFIELD\(u32, ([^,;]+), (\d+)\) = (?:\(u32\)\()?0\)?;',r'FIELD(float, \1, \2) = 0.0f;',b)))
    X=re.compile(r'\bFIELD\(u8, ([^,;]+), (\d+)\) = (?:\(u8\))?\(?([01])\)?;')
    if X.search(b): R.append(('rb',h+X.sub(lambda m:'FIELD(bool, %s, %s) = %s;'%(m[1],m[2],'true' if m[3]=='1' else 'false'),b)))
    Y=re.compile(r'\(\(u8\*\)(\w+)\)\[(\d+)\] = \(u8\)\(([01])\);')
    if Y.search(b): R.append(('rb2',h+Y.sub(lambda m:'((bool*)%s)[%s] = %s;'%(m[1],m[2],'true' if m[3]=='1' else 'false'),b)))
    F=[f for f in dict.fromkeys(re.findall(r'->(f_[0-9a-f]+) = \(u8\)\([01]\);',b))]
    if F: R.append(('rb3',re.sub(r'\bu8 (%s);'%'|'.join(F),r'bool \1;',h)+b))
    if z<.12:
        # stores anywhere in a run of simple statements: swap with one of the next three
        P=re.split(r'(?<=[;{}]) ',b); st=lambda t: ' = ' in t and t.endswith(';') and not re.match(r'(if|for|while|return|else|do|switch|case|\})\b?',t)
        O=[]
        for q in range(len(P)):
            if not st(P[q]): continue
            for d in (1,2,3):
                if q+d>=len(P) or not st(P[q+d]): break
                L=P[:]; x=L.pop(q); L.insert(q+d,x); O.append(('mv%d+%d'%(q,d),h+' '.join(L)))
                if d>1: L=P[:]; x=L.pop(q+d); L.insert(q,x); O.append(('mv%d-%d'%(q+d,d),h+' '.join(L)))
        R+=O[:70]
    return R
