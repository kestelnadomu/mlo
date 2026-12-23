"""mlo: modular latent operation, read -> operate -> render.

    reader   = Reader(["X", "T", "D", "U"]).fit(z, states)        # psi
    operator = LinearSCM(levels, parents, noise).do(X=3)          # omega_S: or any states -> states function
    renderer = FlowRenderer(["X", "T", "D", "U"]).fit(z, states)  # rho
    result   = Pipeline(reader, operator, renderer)(z_test)       # omega_Z, the MLO
"""

from mlo.pipeline import Pipeline, Result, evaluate, evaluate_samples, factual_score
from mlo.reader import OutOfFold, Reader, cross_fit, mean_predict, mean_proba, mean_sample, state_metrics
from mlo.renderer import (
    RENDERERS,
    ConstantRenderer,
    EditorRenderer,
    FlowRenderer,
    GroupOTRenderer,
    IdentityRenderer,
    OTEditorRenderer,
    OTFlowRenderer,
    Renderer,
    StateEffectRenderer,
)
from mlo.scm import LinearSCM

__all__ = [
    "RENDERERS",
    "ConstantRenderer",
    "EditorRenderer",
    "FlowRenderer",
    "GroupOTRenderer",
    "IdentityRenderer",
    "LinearSCM",
    "OTEditorRenderer",
    "OTFlowRenderer",
    "OutOfFold",
    "Pipeline",
    "Reader",
    "Renderer",
    "Result",
    "StateEffectRenderer",
    "cross_fit",
    "evaluate",
    "evaluate_samples",
    "factual_score",
    "mean_predict",
    "mean_proba",
    "mean_sample",
    "state_metrics",
]
