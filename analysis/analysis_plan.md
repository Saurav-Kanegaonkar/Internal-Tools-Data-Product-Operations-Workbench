# Analysis plan

The workbench models an internal operating loop: define metrics, observe reporting work, measure self-service use, and turn tool requests into a visible delivery sequence.

1. Profile reporting runs by delivery mode, freshness and error signal.
2. Compare workflow duration and rework for manual versus automated steps.
3. Rank unresolved requests using demand, aging, impact, effort and recurring manual hours.
4. Review dashboard usage for adoption and drill-down behavior.
5. Validate reproducibility with the SQL checks and deterministic generator.

EDA includes delivery-mode distributions, workflow step duration, request type/age segments, error flags, and data-quality fields. Outliers are retained because a long or stale run is operationally important rather than noise.
