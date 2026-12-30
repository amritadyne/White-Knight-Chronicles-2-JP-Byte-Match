import re,sys
t=open(sys.argv[1]).read().split('\n'); regs=[tuple(map(int,p.split(','))) for p in sys.argv[2].split()]
fr={}; info={}
for l in t:
  m=re.match(r'Basic block (\d+).*freq (\d+)',l)
  if m: fr[int(m[1])]=int(m[2])
  m=re.match(r'Register (\d+) used (\d+) times across (\d+) insns',l)
  if m: info[int(m[1])]=(int(m[2]),int(m[3]))
cur=None; refs={}
i=0; txt='\n'.join(t)
for m in re.finditer(r'\((?:insn|jump_insn|call_insn)\S* \d+ \d+ \d+ (\d+) (.*?)(?=\n\n|\n\((?:insn|jump_insn|call_insn|note|barrier|code_label))',txt,re.S):
  b=int(m[1]); body=m[2]; body=re.split(r'\n    \((?:expr_list|insn_list|nil)',body)[0]
  body=re.split(r'\}? \((?:nil|insn_list|expr_list)',body)[0]
  for r in re.findall(r'\(reg\S* (\d+)',body): refs.setdefault(int(r),[]).append(b)
import math
def pri(r,s):
  n,L=info[r]; f=sum(max(1,int(fr[b]*s)//10) for b in refs[r]); return int(int(math.log2(n))*f*10/L)
for a,b in regs:
  print(a,b,'refs',len(refs[a]),info[a],[fr[x] for x in refs[a]],'|',len(refs[b]),info[b],[fr[x] for x in refs[b]])

for s in [k*.02 for k in range(1,600)]:
  w="".join(">" if pri(a,s)>pri(b,s) else "=" if pri(a,s)==pri(b,s) else "<" for a,b in regs)
  if w!=globals().get("lw"): print(round(float(s),2),w,[(pri(a,s),pri(b,s)) for a,b in regs]); lw=w
