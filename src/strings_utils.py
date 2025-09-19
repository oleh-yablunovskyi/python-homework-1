def print_string(s: str) -> None:
    """Print string to console."""
    _ensure_str(s, "print_string")
    print(s)

def analyze_case(s: str) -> str:
    """
    Return 'ВСІ ВЕЛИКІ' if s is all uppercase,
    'ВСІ МАЛІ' if s is all lowercase,
    otherwise 'ЗМІШАНІ'.
    """
    _ensure_str(s, "analyze_case")
    if s.isupper():
        return "ВСІ ВЕЛИКІ"
    if s.islower():
        return "ВСІ МАЛІ"
    return "ЗМІШАНІ"

def _ensure_str(value, func_name: str) -> None:
    """Validate that value is a string."""
    if not isinstance(value, str):
        raise TypeError(f"{func_name} expected str, got {type(value).__name__}")
