"""und.py LO HI MAX: open functions without a near source, by size"""
import os,re,sys; S=os.environ['S']; lo,hi,mx=int(sys.argv[1],16),int(sys.argv[2],16),int(sys.argv[3]); done=set(open(S+'/m_new.txt').read().split())|{l.split()[0] for l in open(S+'/qsyms.txt') if l.strip()}
b=set(l.split()[0] for l in open(S+'/best.txt') if l.strip()); um=set(open(S+'/um.txt').read().split())
rows=[l.split() for l in open('config/functions.txt') if re.match('[0-9a-f]{8} ',l)]
hk=[(int(s,16),a) for a,s in rows if lo<=int(a,16)<hi and a not in done and a in um]; print(len(hk),'open,',sum(s for s,a in hk),'bytes; with near source',sum(a in b for s,a in hk))
nd=sorted(x for x in hk if x[1] not in b and x[0]<=mx); print(len(nd),' '.join('%s:%d'%(a,s) for s,a in nd))
