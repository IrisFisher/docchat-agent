from git import Repo
import glob
from tools.grep import grep
from tools.safe import is_path_safe

def rm(path):
    repo = Repo('.')
    files = sorted(glob.glob(path))
    if files:
        for file in sorted(glob.glob(path)):
            if not is_path_safe(file):
                continue
            repo.index.remove([file], working_tree = True)
    else:
        return ('No files match the given path.')
    
    repo.index.commit('[docchat] rm <' + path + '>')

