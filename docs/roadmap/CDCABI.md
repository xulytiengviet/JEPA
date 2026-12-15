# CDCABI integration — v0.3 research profile

CDC-1.0 draft / reference 0.2.0, pinned [upstream revision](
https://github.com/xulytiengviet/CDCABI/tree/12b66542d0d13976807a1a76df49cb4eab3a33a8). See [ABI](https://github.com/xulytiengviet/CDCABI/blob/12b66542d0d13976807a1a76df49cb4eab3a33a8/spec/ABI.md). The implementation is independent; no CDCABI source is vendored because upstream does not specify a license. No upstream license or project ownership is changed.

[Open standalone browser lab](../cdcabi-lab/index.html) · [INTACT Micro Lab](INTACT_MICRO.md).

## Reproduce

```sh
node scripts/cdcabi_audit.cjs --check
node scripts/cdcabi_audit.cjs > cdcabi-audit.json
node scripts/intact_micro.cjs > intact-float.json
```

The optional projection hook routes encoder, residual Forward and shared actor dense rows through CDC-T5 packed signed INT8 dot. Existing float training and checkpoints remain unchanged. Quantization is post-training, not QAT. Each row uses mean absolute weight scale, threshold 0.5 times that scale; activation uses max absolute value / 127, symmetric INT8, round and clip. Accumulator is exact in int32 range. Dequantize with both scales. Bias, nonlinearities, residual and latent remain float. B27 symbol IDs are not latent coordinates; exact source UTF-8 and oracle identity belong to the language layer, not numerical quantization.

## Evidence

The generated evidence records 416 individual ABI checks, original INTACT gradient and recurrence checks, plus paired float vs quantized evaluation on the same three full-actor checkpoints and independent episodes (700 training updates). No seeds excluded. Float micro architecture is intentionally small; no paper benchmark reproduction claim.

| Seed | Float success | T5 success | Rank T5 | Action R2 T5 | Research gate |
|---|---:|---:|---:|---:|---|
| 0 | 88% | 18% | 1.941 | 0.815 | FAIL |
| 1 | 65% | 13% | 1.986 | 0.699 | FAIL |
| 42 | 52% | 6% | 1.996 | 0.606 | FAIL |

Research gate: paired success loss ≤5 percentage points, rank ≥1.5, trace ratio within 0.5–2, action R² loss ≤0.1. This is not a universal collapse or safety standard. No tuning after outcome. 0/3 pass. Failures remain in the evidence. Estimated packed weights + FP32 row scales + FP32 bias: 228 B vs 896 B float32. This excludes headers, runtime allocations, training state and JS representation; scales in JS actually use double. No speedup claim.

## Boundaries

Native C, WASM, ESP32-S3 and full Lensemble integration are pending. The local JS subset is tested against the documented ABI rules and example, not the upstream C binary. No arbitrary reinterpretation of RC3, TCB1/TCW1 or GGUF. No converter vendoring; the CVNSS oracle is separately pinned in the manifest and must be supplied with authorization. GIS topology and metric coordinates remain exact. Federation must align latent gauges before averaging; Hadamard actor interaction is not generally rotation-equivariant. Existing Collapse Lab and historic INTACT evidence remain intact. Future work: compare against native scalar reference, QAT and code utilization, matched CEM baseline, obstacle-aware spatial tests and exact routing fallback.
