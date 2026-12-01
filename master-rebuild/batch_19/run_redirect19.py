import sys, os
script, out = sys.argv[1], sys.argv[2]
src = open(script, encoding="utf-8").read()
import re
n = len(re.findall(r'^OUT = .*$', src, flags=re.M))
assert n == 1, n
src = re.sub(r'^OUT = .*$', "OUT = " + repr(out), src, flags=re.M)
src = src.replace("マスター（下書き916品種）", "マスター（下書き55品種）")
sys.argv = [script] + sys.argv[3:]
g = {"__name__": "__main__", "__file__": os.path.abspath(script)}
exec(compile(src, script, "exec"), g)
