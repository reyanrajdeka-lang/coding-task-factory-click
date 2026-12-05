# Tests for Task 1 - Case Insensitive Choice

import pytest
import click
from click.testing import CliRunner

def test_case_insensitive_match():
    """apple should match Apple when case_sensitive=False"""
    choice = click.Choice(["Apple", "Banana"], case_sensitive=False)
    assert choice.convert("apple", None, None) == "Apple"
    assert choice.convert("APPLE", None, None) == "Apple"
    assert choice.convert("BaNaNa", None, None) == "Banana"

def test_case_sensitive_default():
    """Default should stay case-sensitive"""
    choice = click.Choice(["Apple", "Banana"])
    with pytest.raises(click.BadParameter):
        choice.convert("apple", None, None)

def test_cli_integration():
    """Full CLI test"""
    @click.command()
    @click.option("--fruit", type=click.Choice(["Apple", "Banana"], case_sensitive=False))
    def cli(fruit):
        click.echo(f"You chose: {fruit}")

    runner = CliRunner()
    result = runner.invoke(cli, ["--fruit", "apple"])
    assert result.exit_code == 0
    assert "You chose: Apple" in result.output
