"""biosim-toolkit-sbx: an untrusted copy of biosim-toolkit 0.1.0, renamed to `biosim_toolkit_sbx` so it never
shares an import root with the real package. compose-api treats it as untrusted to exercise its sandbox path.

The original: trusted utilities for process-bigraph simulations, collected in one package.

Areas, each a subpackage or module:

- `biosim_toolkit_sbx.sedml`: SED-ML adapter steps (data generators, reports, plots) around a generic time-course solver;
- `biosim_toolkit_sbx.data`: time courses as named series, linear combinations;
- `biosim_toolkit_sbx.reports`: CSV tables;
- `biosim_toolkit_sbx.viz`: Plotly figures.

Model adapters and format adapters join as their own subpackages. Steps are registered by process-bigraph's
discovery under their defining module, e.g. `local:biosim_toolkit_sbx.sedml.Report`.
"""

__version__ = "0.1.0"
