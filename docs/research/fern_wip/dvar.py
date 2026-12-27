# for every matched/kept source whose symbol is a ctor/dtor, compile and look for its sibling variants (C1/C2/D0/D1/D2) not matched yet: same object body as an unmatched target?
import os,re,glob,subprocess
S=os.environ['S']; ok={f[:8] for f in os.listdir(S+'/hkok')}
rest={l[:8]:l for l in open(S+'/rem_all.txt')} if os.path.exists(S+'/rem_all.txt') else {}
print(len(rest))
