"""Hong Kong AI Law Brain package: the public import surface for the local-first legal-practice brain, tying the CLI/front desk to the brain router, seven specialist wrappers, core Hong Kong legal helpers, MCP tools, and the pre-cloud pseudonymisation gateway."""

__version__ = "2.0.0"

from .cli import main

__all__ = ["main", "__version__"]
