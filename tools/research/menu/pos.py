"""pos.py ADDR STMT-prefix... : try each statement at every position of the longest store run in the uk draft"""
import sys,re; exec(open("/tmp/claude-0/rc.py").read())
a=sys.argv[1]; s=load(a)
m=max(re.finditer(r'(?:(?:\*\([^;{}]*\)|s->[\w.>\-\[\]]+) = [^;{}()]*(?:\([^;{}()]*\))?[^;{}()]*; ?){3,}',s),key=lambda m:m.end()-m.start())
L=[x.strip()+';' for x in m[0].split(';') if x.strip()]
V=[]
for i in range(len(L)):
    r=L[:i]+L[i+1:]
    for j in range(len(r)+1): V.append(' '.join(r[:j]+[L[i]]+r[j:]))
V=list(dict.fromkeys(V))
t(a,s[:m.start()]+'QQ '+s[m.end():],[('QQ',V)],show=2)
