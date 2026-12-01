def frost_warning(temperature):
    '''Describe whether the temperature is at or below freezing.


    >>> frost_warning(-2)
    'frost'
    >>> frost_warning(0)
    'frost'
    >>> frost_warning(8)
    'clear'
    '''
    if temperature <= 0:
        return 'frost'
    return 'clear'