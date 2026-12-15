# CDCABI QAT and deployment — v0.4 research

New original extensions in research_nc marked LicenseRef-JEPA-NC-1.0 are non-commercial source-available; existing Apache-2.0 code remains Apache-2.0, including the adapted micro QAT trainer. No relicensing of upstream. See [license](https://github.com/xulytiengviet/JEPA/blob/main/research_nc/LICENSE).

## Evidence

Historical seeds 0,1,42 (exploratory; not independent confirmatory seeds). Exact T5/INT8 forward during QAT, surrogate straight-through backward uses dequantized weights and unquantized inputs, ignores scale gradients. 1400 updates after 700 float, goal weight .2 instead of .05; effects cannot be attributed to QAT alone. Hybrid is separate from QAT: 16 PTQ layer masks, chosen using disjoint calibration seed+50000 only; float fallback per layer.

| Seed | Float | PTQ | QAT all | Hybrid | QAT gate | Hybrid gate | Hybrid bytes |
|---|---:|---:|---:|---:|---|---|---:|
| 0 | 88% | 18% | 68% | 88% | FAIL | PASS | 874 |
| 1 | 65% | 13% | 34% | 66% | FAIL | PASS | 868 |
| 42 | 52% | 6% | 43% | 50% | FAIL | PASS | 868 |

No unconditional release of quantized controller. Full QAT gate 0/3; hybrid gate 3/3. Float remains default. Bytes are estimates for weights/scales/bias, not measured RAM. No physical action safety guarantee.

## Reproduction

```sh
node research_nc/qat_audit.cjs
node research_nc/cvnss_oracle.cjs /path/to/authorized/converter.js "Tôi yêu tiếng Việt."
cmake -S research_nc/native -B build/native
cmake --build build/native
ctest --test-dir build/native --output-on-failure
```

Oracle pin: converter blob 1d9d336bf19d8aa59807761cf02f99f35718748e; commit 622ef8808f172f91d38c30ea595000c26906188a; version 5.0.0-audit-safe; SHA256 8137cdf0949444f5e7cec215befc9391d768701c9dafc5f93adcf3d0e58ba708. Source retained losslessly, CVSS projection verified. Oracle code not copied; trusted authorized input required; VM is not a security sandbox. Oracle selfTest executed on fetched source in V8: 23 tests pass; Node file-hash path requires actual authorized bytes. No language intent model is trained.

Native C is a scalar T5 kernel, not full JEPA runtime. Emscripten and ESP-IDF smoke build configurations added; build/physical tests pending CI/hardware. Existing default federation is not changed. A separate opt-in research adapter wraps invoked nn.Linear projections during the real Participant inner loop, retains float master parameters and private action-conditioning head, and adds a two-client Coordinator round smoke to CI. Fused attention projections and INTACT actor federation are not implemented; the test does not establish multi-round gauge stability, quality or production conformance. This research run is not encoded in the normal configuration manifest and must not be used as claim-grade evidence. No claim of full Lensemble integration, DP or secure aggregation. Existing Pages workflow unchanged; publication not verified. Next: fresh seeds, layerwise QAT with action consistency, real obstacle environment, exact SIGReg and matched CEM, native model serialization, federation gauge tests.

Native C local smoke: compiled with C99 and -Wall -Wextra -Werror, selftest returned 0, and 1,000 deterministic random vectors (seed 42, lengths 1–199) matched the exact Python dot-product oracle. WASM/ESP32-S3 builds and two-client federation smoke await CI. Run `python -m pytest research_nc/test_federated_qat.py -q` with installed dev dependencies.
