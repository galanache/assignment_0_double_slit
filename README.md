# Photon Evidence Lab — Assignment 0

An interactive desktop double-slit experiment, built independently from scratch. The planned original design combines an optical bench, an intensity profile and individual detections that accumulate over time. **Current status: complex amplitudes and single- and double-slit scalar diffraction and screen intensity sampling; the simulation and its interface are not implemented yet.**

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

Open `htmlcov/index.html`. In `coverage.json`, separately require `covered_lines / num_statements` and `covered_branches / num_branches` of at least 0.99 (when a denominator is zero, that metric is not applicable). Run `python -m pydoc core.complex_value core.diffraction core.interference core.screen` for the currently implemented API. Committed HTML reports, the generated API documentation, and the illustrated user manual are planned milestone deliverables, not yet available.

## Architecture

- `core/`: GUI-independent mathematical primitives and algorithms written from scratch.
- `domain/` (planned): parameter validation and simulation services, independent of the UI.
- `ui/` (planned): a thin Tkinter application that presents service results and handles invalid entries.
- `tests/`: independent unit tests, with integration tests to follow when services exist.

The core includes Cartesian complex amplitudes. An amplitude at phase θ is `(cos θ, sin θ)`. Adding amplitudes before computing their squared magnitude models coherent interference; components and operation results must be finite.

Scalar Fraunhofer diffraction now provides `sinc(x)` (including the continuous limit at zero), normalized single-slit field amplitude and relative intensity. The phase is `π (width / wavelength) sin(angle)`; the amplitude is its sinc and the intensity is its square. Width and wavelength use the same units; the angle is in radians in the forward half-plane. The model describes the far-field envelope, not near-field propagation or absolute intensity.

Two identical slits separated center-to-center by at least their width add opposing-phase complex fields in coherent mode and add intensities in distinguishable mode. Both modes use the coherent central maximum as the intensity reference (1 for coherent, 0.5 for distinguishable).

The screen profile divides a finite screen into 1–100,000 equal-width bins and evaluates the chosen slit model at each bin center using the angle atan2(position, distance). The result is a relative intensity profile, not yet a probability distribution or detection sampler.

Verified on December 24, 2026: 20 tests passed; core line coverage 97/97 and branch coverage 38/38.

## Remaining work

- [x] Implement and test complex amplitudes from scratch.
- [x] Implement scalar single-slit diffraction.
- [x] Implement coherent/which-path double-slit modes.
- [x] Implement an intensity grid.
- [ ] Implement a seeded detection sampler and validated configuration/service.
- [ ] Develop the optical bench, controls, intensity profile, and detection animation.
- [ ] Complete integration testing, coverage and API reports, illustrated manual, and clean-install verification.

Next step: convert the screen intensity grid into a probability distribution and implement seeded detection sampling.
