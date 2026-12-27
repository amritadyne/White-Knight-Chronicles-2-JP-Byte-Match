# clean.py FILE...: drops tplrand junk (empty constructors, bool padding) if the template stays exact; writes to ti/done
import sys,re,os; sys.path.insert(0,'tools/research/menu'); import vary
for f in sys.argv[1:]:
    s=open(f).read(); a=re.search(r'// for: (\w+)',s)[1]; out='build/try/ti/done/%s.cpp'%a
    if os.path.exists(out) and '() {}' not in open(out).read(): continue
    t=re.sub(r'\b(\w+)\(\) \{\} ?',lambda m:'' if re.search(r'struct %s \{'%m[1],s) else m[0],s); t=re.sub(r'\bbool (z\w*\[)',r'char \1',t)
    u=t.replace(' u64 fn_%s('%a,' void fn_%s('%a) if not re.search(r'return \S',t[t.index('fn_%s('%a):]) else t
    for n,x in (('full',u),('clean',t),('raw',s)):
        z=vary.score(x)[0]
        if z==0: open(out,'w').write(x); print(a,n); break
    else: print(a,'NOT EXACT',z)
