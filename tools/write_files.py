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

    for file in files:   
        
        if not is_path_safe(file['path']):
            return 'Unsafe path'
        try:
            print(file['path'])
            with open(file['path'], 'w', encoding='utf-8') as f:
                f.write(file['contents'])
            if '.py' in file['path']:
                output += (doctests(file['path']))
            repo.index.add([file['path']])
        except (OSError, UnicodeError):
            output += 'Cannot read file' + file['path']
        
        repo.index.commit('commit from python')
        origin = repo.remotes[0]
        origin.push()
    
    return output 

#print(write_files([{'path': 'tools/test.txt','contents': 'helloooo'}, {'path': 'tools/test2.py', 'contents': """def frost_warning(temperature):
#    '''Describe whether the temperature is at or below freezing.
#
#
#    >>> frost_warning(-2)
#    'frost'
#    >>> frost_warning(0)
#    'frost'
#    >>> frost_warning(8)
#    'clear'
#    '''
#    if temperature <= 0:
#        return 'frost'
#    return 'clear'"""}],'testing'))