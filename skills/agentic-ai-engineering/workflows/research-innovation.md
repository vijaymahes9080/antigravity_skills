# Research & Innovation Workflow

Use for novel architectures, custom orchestration ideas, or framework evaluations.

1. **State Research Problem**: Name the concrete bottleneck (latency, context cost, reliability, coordination overhead, memory).
2. **Survey Prior Art**: Check official docs, peer-reviewed papers, and open-source implementations; do not claim novelty prematurely.
3. **Formulate Falsifiable Hypothesis**: e.g., *"Disjoint context handoffs reduce token spend by ≥25% at equal task pass rate vs. shared transcript."*
4. **Design Minimal Controlled Experiment**: Hold model, dataset, and rubric constant; isolate one variable.
5. **Prototype Minimally**: Build the smallest runnable prototype using deterministic/mock or authorized API runners.
6. **Measure & Record Negatives**: Report pass rate, variance, latency, tokens, peak RAM, and failure cases — including **negative results**.
7. **Classify Outcome**: Label strictly as `ESTABLISHED`, `PROMISING_HYPOTHESIS`, `INCONCLUSIVE`, or `REJECTED`.
