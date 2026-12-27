# gm2keep.py ADDR...: best_ADDR.txt -> keep format (suffixes stripped, symbol recomputed from the lengths)
import os,re,sys,bat
S=os.environ['S']
for a in sys.argv[1:]:
    t=open(S+'/gm/best_%s.txt'%a).read(); t=re.sub(r'(?m)^(//(?! as)|#include|#pragma).*\n','',t).replace('extern "C" void stub_any();\n','')
    m=re.search(r'// as (\S+) '+a,t); s=m[1]; o='';i=0; suf='_'+a
    while i<len(s):
        k=re.match(r'\d+',s[i:])
        if k:
            n=int(k[0]); j=i+len(k[0]); nm=s[j:j+n]
            if len(nm)<n: nm=s[j:]
            q=nm[:-len(suf)] if nm.endswith(suf) else nm
            o+=str(len(q))+q; i=j+n
        else: o+=s[i]; i+=1
    t=t.replace(s,o).replace(suf,''); r,D=bat.score(a,[t]); print(a,o,r,getattr(bat.comp,'err','')[:200] if r[0]>900 else ''); open(S+'/keep/hj_%s.cpp'%a,'w').write(t)
