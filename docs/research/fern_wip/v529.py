import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from v526 import *
t=base('d','a','j'); a=t.index('VU m = (VU)vec_and'); z_=t.index('} }',a); body=t[a:t.index('\n',a)]; print(body[:400])
A0='if ('+A1+') { if (out) { '; assert A0 in t
HB='struct hkB { char b; hkB() {} hkB(bool x) { b = x; } operator bool() const { return b != 0; } };\n'
TS='''static inline @R tst(const Bx& b, const V4& mn, const V4& mx) { VU m = (VU)vec_and(vec_cmpge(mx.q, b.lo.q), vec_cmpge(b.hi.q, mn.q)); m = vec_or(g_mask.m[14], m); return vec_all_eq(m, (VU)vec_splat_s32(-1)); }
static inline @R ovl(const Bx& a, const Bx& b) { VU m = (VU)vec_and(vec_cmpge(a.hi.q, b.lo.q), vec_cmpge(b.hi.q, a.lo.q)); m = vec_or(g_mask.m[14], m); return vec_all_eq(m, (VU)vec_splat_s32(-1)); }
'''
calc=t[a:t.index(A0)]
H={'0':(A0,'',''),'b':('bool hit = '+A1+'; if (hit) { if (out) { ','',''),'i':('int hit = '+A1+'; if (hit != 0) { if (out) { ','',''),'hk':('hkB hit = '+A1+'; if (hit) { if (out) { ',HB,''),
'hk2':('hkB hit = (bool)'+A1+'; if (bool(hit)) { if (out) { ',HB,''),
'fi':('if (tst(b, (const V4&)mn, (const V4&)mx)) { if (out) { ',TS.replace('@R','int'),'x'),'fb':('if (tst(b, (const V4&)mn, (const V4&)mx)) { if (out) { ',TS.replace('@R','bool'),'x'),'fh':('if (tst(b, (const V4&)mn, (const V4&)mx)) { if (out) { ',HB+TS.replace('@R','hkB'),'x'),
'oh':('Bx pb; pb.lo.q = mn; pb.hi.q = mx; if (ovl(pb, b)) { if (out) { ',HB+TS.replace('@R','hkB'),'x'),'oi':('Bx pb; pb.lo.q = mn; pb.hi.q = mx; if (ovl(pb, b)) { if (out) { ',TS.replace('@R','int'),'x')}
def var(h,tt=None):
  x=(tt or t); c,p,d=H[h]; x=x.replace((calc if d else '')+A0,c); return x.replace('struct Ty {',p+'struct Ty {')
def minpad(x,lo=0,hi=20):
  for n in range(lo,hi,2):
    if feat(comp(SY3,pad(x,n),HK))[0]=='X': return n
  return None
if __name__=='__main__':
 for h in H:
  try: x=var(h); print(h,feat(comp(SY3,x,HK)),minpad(x))
  except Exception as e: print(h,'err',str(e)[:80])
