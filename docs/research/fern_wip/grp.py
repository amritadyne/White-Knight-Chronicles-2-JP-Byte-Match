import re,collections,sys
C=collections.defaultdict(list)
n=lambda t: re.sub(r'<.*','',re.sub(r'0x\w+|\b[0-9a-f]{2,}\b|-?\d+(?=\()','#',re.sub(r'\b[rf]\d+\b','R',t))).strip()
for l in open(sys.argv[1]):
    p=l.split(None,3)
    if len(p)<4 or p[1]=='0': continue
    k=tuple(sorted({(n(x.partition('|')[0]),n(x.partition('|')[2])) for x in p[3].strip().split(' ; ')}))
    C[k].append(p[0])
for k,v in sorted(C.items(),key=lambda x:-len(x[1]))[:int(sys.argv[2])]: print(len(v),' ; '.join(a+' | '+b for a,b in k)[:150],v[:4])
