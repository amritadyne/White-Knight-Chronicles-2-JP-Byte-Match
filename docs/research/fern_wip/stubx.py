"extern \"C\" around static stub_ functions, so that the checker sees them as placeholders"
import sys,re
for f in sys.argv[1:]:
  t=open(f).read(); n=re.sub(r'^(static [^\n{]*\bstub_[0-9a-f]{8}\([^\n]*\}) *$',r'extern "C" { \1 }',t,flags=re.M)
  if n!=t: open(f,'w').write(n)
