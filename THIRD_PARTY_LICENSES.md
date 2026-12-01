# Third-party licenses

Agent Image Studio is licensed under Apache-2.0 (see `LICENSE` and `NOTICE`). It depends on the
packages below, which are installed from PyPI and are **not bundled** in this repository.
License identifiers are as published by each project; verify the version you install
(e.g. `pip install pip-licenses && pip-licenses`) before redistributing a packaged build.

## Required dependencies

| Package | License | Project |
|---|---|---|
| mcp (Model Context Protocol SDK) | MIT | https://github.com/modelcontextprotocol/python-sdk |
| Pillow | MIT-CMU (HPND) | https://python-pillow.org |
| NumPy | BSD-3-Clause | https://numpy.org |
| opencv-python-headless | Apache-2.0 (wheels bundle third-party libraries under their own licenses) | https://github.com/opencv/opencv-python |
| Pydantic | MIT | https://github.com/pydantic/pydantic |
| PyYAML | MIT | https://github.com/yaml/pyyaml |
| Requests | Apache-2.0 | https://github.com/psf/requests |

## Optional dependencies

| Package | License | Notes |
|---|---|---|
| rembg | MIT | Downloads pretrained model weights on first use; **weights carry their own licenses** — check them before commercial use. |
| onnxruntime | MIT | |
| psd-tools | MIT | |
| pywin32 | PSF-2.0 | Windows only. |

## Development dependencies

| Package | License |
|---|---|
| pytest | MIT |
| ruff | MIT |

## Disclaimers

### GIMP
GIMP is free software licensed under the GNU GPL v3+. It is an **optional, separately installed**
program. Agent Image Studio invokes it as an external process and does not include, modify or
redistribute GIMP. You must obtain GIMP yourself from https://www.gimp.org and comply with its license.

### Adobe Photoshop
Adobe and Photoshop are trademarks of Adobe Inc. Agent Image Studio is **not affiliated with,
endorsed by or sponsored by Adobe**. The optional Photoshop adapter only talks to a copy of
Photoshop that you have installed and licensed yourself; no Adobe software is included.
References to "Photoshop-style" tools are descriptive only.

### Images and reference material
Agent Image Studio contains no third-party images. Images, references or other content that the
tool, an AI agent or you retrieve, import or download (for example from Wikimedia Commons, Openverse
or any website) remain under their **own licenses and terms**. The tool records provenance in
project files and `.credits.json` as a convenience only; it does not verify, grant or guarantee
any rights. You are solely responsible for confirming that your use of such material, and of any
output derived from it, is lawful. The pattern library stores only measured, non-expressive data
(palettes, proportions) with links to its sources.
