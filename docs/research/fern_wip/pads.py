"""pads(addr, text, mark): scans 0..1020 dummy declarations inserted before `mark` (default: before the last function)"""
from hv1 import *
def pads(a,b,mark,rng=range(0,1021,12),out='hp/pads',form='enum { %s };\n'):
  init(a,b); assert mark in b
  def f(k): return b.replace(mark,(form%', '.join('pd_%d'%i for i in range(k)) if k else '')+mark,1)
  J=[(f(k),k) for k in rng]; R=ev(J,out=out,top=6); return f,R
