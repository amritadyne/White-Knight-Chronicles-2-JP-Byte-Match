# unmatched functions of plain2.out without a draft or parked line
import os,re,glob,sys
S=os.environ['S']; pk=open(S+'/parked.txt').read(); um=open(S+'/unm.now').read()
d=set()
for g in ('/*.cpp','/p1/*.cpp','/hp/*.cpp','/qout/*.cpp','/sw/*.cpp'):
    for f in glob.glob(S+g):
        for a in re.findall(r'00[0-9a-f]{6}',os.path.basename(f)): d.add(a)
seen=set(); n=0
for l in open(S+'/plain2.out'):
    a=re.search(r'\b(00[0-9a-f]{6})\b',l)
    if not a or a[1] in d or a[1] in pk or a[1] in seen or a[1] not in um: continue
    seen.add(a[1]); print(l.strip()[:60]); n+=1
    if n>=int(sys.argv[1]): break
