"""Run one check and detect changes to Git-visible inputs."""
import hashlib, os, pathlib, subprocess, sys
def git(*args):
    return subprocess.check_output(['git',*args])
def snapshot():
    root = pathlib.Path(os.fsdecode(git('rev-parse','--show-toplevel').rstrip(b'\r\n')))
    digest = hashlib.sha256(git('rev-parse','HEAD'))
    files = git('-C',str(root),'ls-files','-z','--cached','--others','--exclude-standard')
    for name in sorted(set(files.split(b'\0')) - {b''}):
        path = root / os.fsdecode(name)
        if path.is_symlink():
            val = b'L'+os.fsencode(os.readlink(path))
        elif path.is_file():
            with path.open('rb') as f:
                val = b'F'+str(path.stat().st_mode).encode()+hashlib.file_digest(f,'sha256').digest()
        elif not path.exists():
            val = b'D'
        else:
            raise ValueError('Unsupported directory or submodule: '+str(path))
        digest.update(hashlib.sha256(name).digest()+hashlib.sha256(val).digest())
    return digest.hexdigest()
if __name__ == '__main__':
    try:
        before = snapshot()
        if len(sys.argv)==1:
            print(before)
            sys.exit(0)
        result = subprocess.run(sys.argv[1:])
        if result.returncode:
            sys.exit('FAILED check, exit '+str(result.returncode))
        if before != snapshot():
            sys.exit('UNVERIFIED: inputs changed')
        print('CHECK PASSED',before)
    except (OSError,ValueError,subprocess.SubprocessError) as error:
        sys.exit('UNVERIFIED: '+str(error))
