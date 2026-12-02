"""Read text files relative to the working directory."""
from pathlib import Path
from tools.safe import is_path_safe
from tools.doctests import doctests
from git import Repo


def write_files(files, commit_message):
    r"""Write UTF-8 text, commit the change, and return the doctest report if the file is Python.
    """
    output = ''
    repo = Repo('.')

    for file in list(files):
        file = dict(file)   
        if not is_path_safe(file['path']):
            output += 'Unsafe path' + str(file['path']) + '\n'
        else:
            try:
                with open(file['path'], 'w', encoding='utf-8') as f:
                    f.write(file['contents'])
                if '.py' in file['path']:
                    output += str(doctests(file['path']))
                repo.index.add([file['path']])
            except (OSError, UnicodeError):
                output += 'Cannot read file' + str(file['path']) + '\n'
        
    repo.index.commit('[docchat] ' + str(commit_message))
    return output 

#write_files([{'path': 'one.txt', 'contents': 'café\n'}, {'path': 'two.txt', 'contents': 'second\n'}], 'add two fixtures')