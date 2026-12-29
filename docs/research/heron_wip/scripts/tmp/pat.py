import re,sys
mt=set(open('/tmp/claude-0/s/mt').read().split())
D={};c=None
for l in open('build/heron/LLall.txt'):
    if l.startswith('== '): c=l.split()[1]; D[c]=[]
    else: D[c].append(re.sub(r'^\s*(>\s*)?\d+\s*','',l.rstrip()))
n=0
for a,L in D.items():
    if a not in mt: continue
    t='|'.join(x for x in L if not re.match(r'(ld|std) r\d+,\d+\(r1\)|mtlr|addi r1',x))
    m=re.search(sys.argv[1],t)
    if m: print(a,len(L),m.group(0)[:200]); n+=1
print(n)
