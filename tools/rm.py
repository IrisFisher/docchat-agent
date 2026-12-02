from tools.grep import grep
from git import Repo

def rm(path):
    repo = Repo('.')
    for file in grep(path).splitlines():
        repo.index.remove([file], working_tree = True)
    
    repo.index.commit('[docchat] rm <' + path + '>')

