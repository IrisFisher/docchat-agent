from git import Repo
import glob
from tools.grep import grep
from tools.safe import is_path_safe

def rm(path):
    repo = Repo('.')
    files = sorted(glob.glob(path))
    if files:
        for file in files:
            if not is_path_safe(file):
                return('Unsafe path' + str(file))
        for file in files:
            repo.index.remove([file], working_tree = True)
    else:
        return ('No files match the given path.')
    
    repo.index.commit('[docchat] rm ' + path)

