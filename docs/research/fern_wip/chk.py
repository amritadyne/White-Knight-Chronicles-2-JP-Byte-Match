import sys,os; sys.path.insert(0,'tools'); S=os.environ['S']
import swd,bat,re
k=900
for f in sys.argv[1:]:
  s=open(f).read(); b=os.path.basename(f)
  fl=['-O3','-fno-strict-aliasing','-fno-exceptions'] if b[:3]=='hk3' else ['-O3'] if b[:2]=='o3' else ['-O2']
  for sy,a in re.findall(r'^// as \.(\S+) ([0-9a-f]{8})',s,re.M):
    k+=1
    try: r=swd.compf(sy,k,s,fl)
    except TypeError: print(b,sy,'missing'); continue
    print(b,sy, str(swd.ERR)[-300:] if r=='x' else bat.sc(bat.target(a),r[1]))
