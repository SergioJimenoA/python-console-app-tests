from typing import Annotated

import typer
from rich import print

app = typer.Typer()


@app.command()
def cl_dist(
    sectionIndex: Annotated[int, typer.Option(help="Section index")],
    polarIndex: Annotated[int, typer.Option(help="Distribution index")],
):
    print(f"[green]Calculating Cl distribution for section {sectionIndex} and distribution {polarIndex}[/green]")


@app.command()
def cd_dist(
    sectionIndex: Annotated[int, typer.Option(help="Section index")],
    polarIndex: Annotated[int, typer.Option(help="Distribution index")],
):
    print(f"[blue]Calculating Cd distribution for section {sectionIndex} and distribution {polarIndex}[/blue]")


if __name__ == "__main__":
    app()