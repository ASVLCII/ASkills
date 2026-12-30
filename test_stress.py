import tempfile,contextlib,io,os
from pathlib import Path
from selection import install,START,END
from unittest.mock import patch
def run(**kw):
 with contextlib.redirect_stdout(io.StringIO()): return install(h,isolated=True,**kw)
with tempfile.TemporaryDirectory(prefix="test space ") as d:
 h=Path(d)
 for p in ['.codex','.claude','.config/opencode','.gemini']: (h/p).mkdir(parents=True)
 g=h/'.codex/AGENTS.md'
 for i in range(10):
  b=('用户 test '+str(i)+'\r\n'*i).encode()
  g.write_bytes(b)
  run()
  for _ in range(5): assert run()==0
  run(remove=True)
  assert g.read_bytes()==b
 print('10 cycles 50 repeats OK')
 for content in [START,END,END+START,START+END+START+END]:
  g.write_text(content)
  try: run()
  except ValueError: continue
  raise AssertionError
 print('4 invalid marker tests OK')
 g.write_bytes(b)
 real=os.replace
 def fail(src,dst):
  if Path(dst).name=='.askills-selection.json': raise OSError('interrupted')
  real(src,dst)
 try:
  with patch('os.replace',fail): run()
 except OSError: pass
 run()
 assert run()==0
 print('retry OK')
