# nz.py [min] [max] : noise sweep over drafts with few wrong lines, hill-climbing two rounds
import sys,os,glob,subprocess
sys.argv=[sys.argv[0]]+sys.argv[1:]
src=open('/tmp/claude-0/noise.py').read().split("if __name__")[0]
exec(src)
lo,hi=int(sys.argv[1]),int(sys.argv[2]); W=sys.argv[3:] 
mt=set(open('/tmp/claude-0/s/mt').read().split()); done={os.path.basename(p)[:8] for p in glob.glob('build/try/ti/done/*.cpp')}
L=W or sorted(os.path.basename(p)[:8] for p in glob.glob('build/heron/uk/*.cpp'))
seen=set(x.split()[0] for x in open('/tmp/claude-0/nz.log')) if os.path.exists('/tmp/claude-0/nz.log') and not W else set()
out=open('/tmp/claude-0/nz.log','a')
for ad in L:
  if ad in mt or ad in done or ad in seen: continue
  f=f'build/heron/uk/{ad}.cpp'
  try:
    s=open(f).read(); base=sc(s)
    if not lo<=base<=hi: continue
    first=base
    for r in range(2):
      H,b,M=noise(s); M=M[:160]
      with ThreadPoolExecutor(3) as ex: Z=sorted(zip(ex.map(lambda q:sc(H+app(b,q)),M),range(len(M))))
      if not Z or Z[0][0]>=base: break
      base=Z[0][0]; s=H+app(b,M[Z[0][1]])
      if base==0: break
    if base<first: open(f,'w').write(s)
    if base==0: subprocess.run(['bash','/tmp/claude-0/fx.sh',ad],stdout=subprocess.DEVNULL)
    out.write(f'{ad} {first} {base}\n'); out.flush()
  except Exception as e: out.write(f'{ad} err {str(e)[:60]!r}\n'); out.flush()
