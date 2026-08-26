import click


@click.command("hello-app")
def hello_app():
    """Print a greeting from the custom command."""
    click.echo("Hello from custom command!")


commands = [hello_app]
