def print_string(s: str) -> None:
    """Print string to console."""
    print(s)

def analyze_case(s: str) -> str:
    """
    Return 'ВСІ ВЕЛИКІ' if s is all uppercase,
    'ВСІ МАЛІ' if s is all lowercase,
    otherwise 'ЗМІШАНІ'.
    """
    if s.isupper():
        return "ВСІ ВЕЛИКІ"
    if s.islower():
        return "ВСІ МАЛІ"
    return "ЗМІШАНІ"

