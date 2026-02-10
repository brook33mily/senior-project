from .detect import detect_language
from .explainers.local_stub import explain_stub

def run_pipeline(code: str) -> dict:
    language = detect_language(code)
    explanation = explain_stub(code, language)
    return {"language": language, "explanation": explanation}
