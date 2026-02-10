from pygments.lexers import guess_lexer
from pygments.util import ClassNotFound

def detect_language(code: str) -> str:
    try:
        lexer = guess_lexer(code)
        return lexer.name.lower()
    except ClassNotFound:
        return "unknown"
