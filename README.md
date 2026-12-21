# Photon Evidence Lab — Assignment 0

An interactive desktop double-slit experiment, built independently from scratch. The planned original design combines an optical bench, an intensity profile and individual detections that accumulate over time. **Current status: initial mathematical foundation only; the simulation and its interface are not implemented yet.**

## Run the tests

Python 3.13 is the target. From the project root, create a private environment, install the development dependency, and run tests:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
```

On Windows, use `.venv\Scripts\activate` instead of `source .venv/bin/activate`.

## Coverage and API reference

```sh
python -m coverage run --branch --source=core -m unittest discover -s tests -v
python -m coverage report --show-missing
python -m coverage json -o coverage.json
python -m coverage html
```

Open `htmlcov/index.html`. In `coverage.json`, separately require `covered_lines / num_statements` and `covered_branches / num_branches` of at least 0.99 (when a denominator is zero, that metric is not applicable). Run `python -m pydoc core.complex_value` for the currently implemented API. Committed HTML reports, the generated API documentation, and the illustrated user manual are planned milestone deliverables, not yet available.

## Architecture

- `core/`: GUI-independent mathematical primitives and algorithms written from scratch.
- `domain/` (planned): parameter validation and simulation services, independent of the UI.
- `ui/` (planned): a thin Tkinter application that presents service results and handles invalid entries.
- `tests/`: independent unit tests, with integration tests to follow when services exist.

This increment adds Cartesian complex amplitudes. An amplitude at phase θ is `(cos θ, sin θ)`. Adding amplitudes before computing their squared magnitude will model coherent interference in later increments; components and operation results must be finite.

## Remaining work

- [x] Implement and test complex amplitudes from scratch.
- [ ] Implement diffraction and an intensity grid.
- [ ] Implement a seeded detection sampler and validated configuration/service.
- [ ] Develop the optical bench, controls, intensity profile, and detection animation.
- [ ] Complete integration testing, coverage and API reports, illustrated manual, and clean-install verification.

Next step: add the small, standalone scalar diffraction model, including its limit at zero angle, before introducing the graphical interface.
