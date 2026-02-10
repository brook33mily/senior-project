def explain_stub(code: str, language: str) -> str:
    return f"This looks like {language} code with {len(code.splitlines())} lines."
