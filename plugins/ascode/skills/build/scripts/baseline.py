"""Create an isolated checkout of a committed Git baseline."""
import pathlib, subprocess, sys, tempfile
def git(*args):
    return subprocess.check_output(['git', *args], text=True).strip()
def baseline(ref='HEAD'):
    repo = pathlib.Path(git('rev-parse','--show-toplevel')).resolve()
    commit = git('rev-parse','--verify','--end-of-options',ref+'^{commit}')
    dest = pathlib.Path(tempfile.mkdtemp(prefix='ascode-baseline-')).resolve()
    if dest.is_relative_to(repo):
        dest.rmdir()
        raise ValueError('Set TEMP outside the repository')
    git('clone','--quiet','--no-local','--no-checkout','--',str(repo),str(dest))
    git('-C',str(dest),'checkout','--quiet','--detach',commit)
    if git('-C',str(dest),'rev-parse','HEAD') != commit:
        raise RuntimeError('Unexpected checkout revision')
    return dest
if __name__ == '__main__':
    print(baseline(*sys.argv[1:]))
