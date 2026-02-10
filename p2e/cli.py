import sys
from pathlib import Path
import typer
from rich import print
from rich.panel import Panel
from .pipeline import run_pipeline

app = typer.Typer()

@app.command()
def explain(file: Path | None = None):
    if file:
        code = file.read_text()
    else:
        code = sys.stdin.read()

    result = run_pipeline(code)
    print(Panel.fit(result["explanation"], title=result["language"]))

if __name__ == "__main__":
    app()
