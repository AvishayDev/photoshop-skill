# Third-party licenses

Agent Image Studio is Copyright AvishayDev and licensed under Apache-2.0 (see `LICENSE` and `NOTICE`).
It depends on the packages below. They are installed from PyPI by the user and are **not bundled**
in this repository. Licenses were verified with `pip-licenses` against the versions installed on
2026-12-01; re-run `pip install pip-licenses && pip-licenses` before redistributing a packaged build.

All licenses below are permissive (MIT, BSD, Apache-2.0, PSF, MIT-CMU) except `certifi` and `tqdm`,
which are under MPL-2.0 (weak, file-level copyleft). Using them unmodified, as this project does,
places no obligation on Agent Image Studio's own code; if you modify their files and distribute
them, those files must stay under MPL-2.0.

## Required dependencies (direct)

| Package | Version checked | License |
|---|---|---|
| mcp | 2.3.0 | MIT |
| pillow | 13.0.0 | MIT-CMU (HPND) |
| numpy | 2.5.5 | BSD-3-Clause (bundled parts: 0BSD, MIT, Zlib, CC0-1.0) |
| opencv-python-headless | 5.1.0.95 | Apache-2.0 |
| pydantic | 2.14.4 | MIT |
| pyyaml | 6.0.4 | MIT |
| requests | 2.34.2 | Apache-2.0 |

## Required dependencies (transitive)

| Package | License | Package | License |
|---|---|---|---|
| annotated-types | MIT | pydantic_core | MIT |
| anyio | MIT | pyjwt | MIT |
| attrs | MIT | python-multipart | Apache-2.0 |
| certifi | **MPL-2.0** | referencing | MIT |
| charset-normalizer | MIT | rpds-py | MIT |
| click | BSD-3-Clause | sse-starlette | BSD-3-Clause |
| h11 | MIT | starlette | BSD-3-Clause |
| httpcore2 | BSD-3-Clause | truststore | MIT |
| httpx2 | BSD-3-Clause | typing-inspection | MIT |
| idna | BSD-3-Clause | typing_extensions | PSF-2.0 |
| jsonschema | MIT | urllib3 | MIT |
| jsonschema-specifications | MIT | uvicorn | BSD-3-Clause |
| mcp-types | MIT | opentelemetry-api | Apache-2.0 |

## Optional extras

| Extra | Package | Version checked | License | Notes |
|---|---|---|---|---|
| `psd` | psd-tools | 1.27.0 | MIT | Pure-Python layered PSD read/write. |
| `rembg` | rembg | 2.0.88 | MIT | Downloads pretrained model weights on first use; **the weights carry their own licenses** (set by each model's authors) — check the model you use before commercial use. |
| `rembg` | onnxruntime | 1.32.0 | MIT | |
| `rembg` (transitive) | scipy, scikit-image, networkx, numba, pooch, lazy-loader, click | — | BSD-3-Clause / BSD | |
| `rembg` (transitive) | imageio, llvmlite | — | BSD-2-Clause (llvmlite also Apache-2.0 WITH LLVM-exception) | |
| `rembg` (transitive) | pymatting, platformdirs | — | MIT | |
| `rembg` (transitive) | protobuf | — | BSD-3-Clause | |
| `rembg` (transitive) | flatbuffers, packaging, tifffile | — | Apache-2.0 / BSD | |
| `rembg` (transitive) | tqdm | 4.70.1 | **MPL-2.0 AND MIT** | |

## Development dependencies

| Package | Version checked | License |
|---|---|---|
| pytest (+ iniconfig, pluggy, pygments) | 9.2.0 | MIT / BSD-2-Clause |
| ruff | 0.17.6 | MIT |
| pip-licenses (audit only, not a dependency) | — | MIT |

## Disclaimers

### GIMP
GIMP is free software licensed under the GNU GPL v3+. It is an **optional, separately installed**
program. Agent Image Studio invokes it as an external process and does not include, modify or
redistribute GIMP. You must obtain GIMP yourself from https://www.gimp.org and comply with its license.

### Trademarks and file formats
Agent Image Studio is an independent project. It is not affiliated with, endorsed by or sponsored by
any image-editing software vendor, and it neither includes nor automates any proprietary image
editor. It implements common, generic image-editing operations (layers, masks, selections,
adjustment layers, blend modes, clone/heal, filters). Support for the layered `.psd` file format is
provided by the open-source `psd-tools` library for interoperability only. All product names,
trademarks and file-format names are the property of their respective owners.

### Images and reference material
Agent Image Studio contains no third-party images. Images, references or other content that the
tool, an AI agent or you retrieve, import or download (for example from Wikimedia Commons, Openverse
or any website) remain under their **own licenses and terms**. The tool records provenance in
project files and `.credits.json` as a convenience only; it does not verify, grant or guarantee
any rights. You are solely responsible for confirming that your use of such material, and of any
output derived from it, is lawful. The pattern library stores only measured, non-expressive data
(palettes, proportions) with links to its sources.
