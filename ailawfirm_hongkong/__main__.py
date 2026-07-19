"""Module entry point for ``python -m ailawfirm_hongkong``; delegates immediately to the CLI front desk so package execution follows the same router, specialist, memory, and tool path as the installed command."""

from .cli import main

main()
