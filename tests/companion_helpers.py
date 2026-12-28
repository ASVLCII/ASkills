import subprocess as sp, tempfile, os,sys,json,random
from pathlib import Path as P
from fractions import Fraction as F
import importlib.util
root=P(__file__).resolve().parents[1]
def tool(g,n,s):
    installed=root/'plugins'/('as'+g)/'skills'/n/'scripts'/(s+'.py')
    assert installed.read_bytes()==(root/'standalone'/('as'+g)/'scripts'/(s+'.py')).read_bytes()
    return str(installed)
def mod(path):
    spec=importlib.util.spec_from_file_location('helper',path)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m
sys.dont_write_bytecode=True
geo=mod(tool('design','graphics','geometry'))
assert geo.frames(2,24)['last']==47
assert geo.axis(100,2)==50
words=mod(tool('write','script','budget'))
assert words.budget(30,6,140)==56
rng=random.Random(19)
for _ in range(1000):
    s=rng.choice([-3,-2,1,2,3,5])
    x,t=rng.randrange(-500,500),rng.randrange(-500,500)
    assert geo.axis(s*x+t,s,t)==x
    d=F(rng.randrange(1,10000),100)
    fps=rng.choice([24,60,F(30000,1001)])
    f=geo.frames(d,fps)
    assert f['last']/F(fps)<d<=f['count']/F(fps)
    pause=d*rng.randrange(101)/100
    rate=rng.randrange(80,240)
    b=words.budget(d,pause,rate)
    assert F(b*60,rate)<=d-pause<F((b+1)*60,rate)
events=mod(tool('research','trends','events'))
def count(rows):
    return events.count('2026-03-01','2026-03-31',[dict(id=k,event_date=d) for k,d in rows])
assert count([('a','2026-01-03')]*6)['confirmed']==0
assert count([('a','2026-03-01'),('b','2026-03-31'),('a','2026-03-01'),('c',None),('d','2026-03-05'),('d','2026-03-06')])==dict(confirmed=2,unresolved=['c','d'])
for fn,args in [(words.budget,(1,2,140)),(geo.axis,(2,0)),(geo.frames,(0,24)),(count,([('x','2026-02-30')],))]:
    try: fn(*args)
    except ValueError:pass
    else:raise AssertionError(args)
print('3000 randomized checks and edge cases passed')
base=tool('code','build','baseline')
verify=tool('code','verify','verify')
py=sys.executable
with tempfile.TemporaryDirectory() as tmp:
    repo=P(tmp)/'repo with spaces'
    repo.mkdir()
    def run(*args,ok=True):
        r=sp.run(args,cwd=repo,text=True,capture_output=True)
        assert (r.returncode==0)==ok,(args,r.stdout,r.stderr)
        return (r.stdout+r.stderr).strip()
    run('git','init','-q')
    a=repo/'a'
    a.write_text('original')
    run('git','add','a')
    run('git','-c','user.name=Test','-c','user.email=test@example.invalid','commit','-qm','fixture')
    a.write_text('staged')
    run('git','add','a')
    a.write_text('unstaged')
    (repo/'new').write_text('untracked')
    old=run(py,verify)
    saved=os.environ.copy()
    os.environ.update(TEMP=tmp,TMP=tmp)
    copy=P(run(py,base))
    os.environ.clear()
    os.environ.update(saved)
    assert copy.parent.samefile(tmp) and (copy/'a').read_text()=='original' and not (copy/'new').exists()
    assert run(py,verify)==old and run('git','show',':a')=='staged' and a.read_text()=='unstaged'
    assert old in run(py,verify,py,'-c','pass')
    assert 'FAILED' in run(py,verify,py,'-c','exit(1)',ok=False)
    assert 'UNVERIFIED' in run(py,verify,'as-missing-runner-54822',ok=False)
    assert 'UNVERIFIED' in run(py,verify,py,'-c',"open('a','w').write('later')",ok=False)
    assert old!=run(py,verify)
print('Isolated checkout, dirty workspace, stale, unavailable, failed and passing checks passed')


edges=mod(tool('design','diagram','edges'))
graph=edges.render([{'from':'A','to':'B','status':'confirmed','evidence':'src/a:5'},
                    {'from':'B','to':'C','status':'possible','evidence':'notes'},
                    {'from':'C','to':'D','status':'confirmed'},
                    {'from':'D','to':'E'}])
assert graph.count(' --> ')==1 and graph.count(' -. uncertain .-> ')==3
assert 'n1["B"] -. uncertain .-> n2["C"]' in graph
assert tool('design','video','geometry')
assert tool('code','build','verify')
print(graph)
