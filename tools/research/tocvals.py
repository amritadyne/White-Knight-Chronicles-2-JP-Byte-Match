"""tocvals.py FILE...: do the constants a matching function loads through the TOC have the original's values? (check.py ignores TOC slots)"""
import sys,struct,re,subprocess,os,tempfile; sys.path.insert(0,'tools'); from classgen import *
from concurrent.futures import ThreadPoolExecutor
o=Original(); fs=dict(load_functions()); T=toc_bases(o); from collections import Counter
FL={'pair':'-O2 -fno-exceptions','hk3':'-O3 -fno-strict-aliasing -fno-exceptions','sg':'-O2','x2':'-O2 -fno-exceptions','o3':'-O3','sn':'-O2 -fno-strict-aliasing'}
near=lambda a:Counter(t for k,t in T.items() if abs(k-a)<0x8000).most_common(1)[0][0]
D=tempfile.mkdtemp(); import fnmatch; from common import load_flags; OV=load_flags()
def secs(b):
  so,=struct.unpack_from('>Q',b,0x28); n,=struct.unpack_from('>H',b,0x3c); si,=struct.unpack_from('>H',b,0x3e)
  H=[struct.unpack_from('>IIQQQQIIQQ',b,so+64*i) for i in range(n)]; st=b[H[si][4]:]
  return [(st[h[0]:st.index(b'\0',h[0])].decode(),h) for h in H]
def one(f):
  t=open(f).read(); rel_=os.path.relpath(f); cf=next((x for q,x in OV if fnmatch.fnmatch(rel_,q)),None); p=os.path.basename(f).split('_')[0]; p=p if p in FL else ('hk3' if re.search('// as \\.\\S+ (00[c-f]|010)',t) else 'sg'); ob='%s/%s.o'%(D,os.path.basename(f))
  r=subprocess.run(['tools/ppu-gcc/bin/ppu-lv2-g++','-w','-maltivec','-Iinclude',*(cf or FL[p].split()),'-c',f,'-o',ob],capture_output=True,text=True)
  if r.returncode: return [f+' compile '+r.stderr[:200]]
  b=open(ob,'rb').read(); Z=secs(b); si={n:i for i,(n,h) in enumerate(Z)}
  h=Z[si['.symtab']][1]; ss=Z[si['.strtab']][1]; stt=b[ss[4]:ss[4]+ss[5]]; sy=[]
  for i in range(h[5]//24):
    n,inf,oth,shn,val,sz=struct.unpack_from('>IBBHQQ',b,h[4]+24*i); sy.append((stt[n:stt.index(b'\0',n)].decode(),shn,val,sz))
  def rel(sec):
    R=[]
    for n,hh in Z:
      if hh[1]==4 and hh[7]==sec:
        for i in range(hh[5]//24):
          of,inf,ad=struct.unpack_from('>QQq',b,hh[4]+24*i); R.append((of,inf>>32,inf&0xffffffff,ad))
    return R
  data=lambda i,of,n: b[Z[i][1][4]+of:Z[i][1][4]+of+n] if Z[i][1][1]!=8 else b'\0'*n
  out=[]; toc=si.get('.toc'); 
  if toc is None: return []
  TR={r[0]:r for r in rel(toc)}
  L=[(m[1],int(m[2],16)) for m in re.finditer(r'^// as (\.\S+) ([0-9a-f]{8})',t,re.M)]
  L+=[(x[0],int(x[0][4:],16)) for x in sy if x[1] and re.match(r'\.fn_[0-9a-f]{8}$',x[0])]
  for nm,a in L:
    q=[s for s in sy if s[0]==nm and s[1]]
    if not q: out.append('%s %08x no symbol'%(f,a)); continue
    _,sec,val,sz=q[0]; tb=near(a)
    for of,sm,ty,ad in rel(sec):
      if not(val<=of<val+sz) or sy[sm][1]!=toc and sy[sm][0]!='.toc': continue
      if ty not in(47,63): continue
      k=(sy[sm][2]+ad); i=(of-val)&~3; w=struct.unpack('>I',o.read(a+i,4))[0]
      if (struct.unpack('>I',data(sec,val+i,4))[0]^w)>>16: continue
      off=(w&0xffff)-((w&0x8000)<<1)
      if (w>>26)==58: off&=~3
      v=struct.unpack('>I',o.read(tb+off,4))[0]
      def alt(d):
        for t2 in set(T.values()):
          try:
            if t2!=tb and struct.unpack('>I',o.read(t2+off,4))[0]==d: return 1
          except Exception: pass
      if k in TR:
        _,s2,_,a2=TR[k]; n2,sh2,v2,_=sy[s2]
        mm=re.match(r'(?:lbl|g|dat|data|str)_([0-9a-f]{8})$',n2)
        if mm:
          if int(mm[1],16)+a2!=v and not alt(int(mm[1],16)+a2): out.append('%s %08x+%x address %s+%x, original %08x'%(f,a,i,n2,a2,v))
        elif sh2 and sh2<0xff00 and Z[sh2][0].startswith('.rodata'):
          d=data(sh2,v2+a2,16)
          try: e=o.read(v,len(d))
          except Exception: e=b''
          
          z=e.find(b'\0'); 
          if z>0 and all(31<c<127 or c in(9,10,13) for c in e[:z]): d,e=d[:z+1],e[:z+1]
          else:
            nx=[x[2] for x in sy if x[1]==s2 and x[2]>v2+a2]; nx=min(nx+[sh2 and Z[s2 if 0 else sh2][1][5]]); L=nx-(v2+a2); L=16 if L>=16 else 8 if L>=8 else 4; d,e=d[:L],e[:L]
          if d[:1]==e[:1]==b'\0' and v==0x11aff30: continue
          if d!=e: out.append('%s %08x+%x data %s, original %s at %08x'%(f,a,i,d.hex(),e.hex(),v))
      else:
        d=struct.unpack('>I',data(toc,k,4))[0]
        
        if d!=v and not (w>>26==50) and not alt(d): out.append('%s %08x+%x value %g (%08x), original %g (%08x)'%(f,a,i,struct.unpack('>f',struct.pack('>I',d))[0],d,struct.unpack('>f',struct.pack('>I',v))[0],v))
  return out
with ThreadPoolExecutor(4) as P:
  n=0
  for r in P.map(one,sys.argv[1:]):
    for l in r: print(l[-260:]); n+=1
print(len(sys.argv)-1,'files',n,'differences')
