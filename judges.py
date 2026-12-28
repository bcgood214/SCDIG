from deepeval.metrics import GEval
from deepeval.metrics.g_eval import Rubric
from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from deepeval.test_case import SingleTurnParams
from deepeval.models import OpenAIModel


def get_metric(
    field_name: str,
    eval_steps: list[str],
    *,
    judge_model: str = "gpt-5.4",
    temperature: float = 0.0,
    include_references: bool = False
):
    params = [SingleTurnParams.INPUT, SingleTurnParams.ACTUAL_OUTPUT]
    if include_references:
        params.append(SingleTurnParams.EXPECTED_OUTPUT)
    return GEval(
        name=f"{field_name}",
        evaluation_steps=eval_steps,
        evaluation_params=params,
        rubric=[
            Rubric(
                score_range=(0, 2), 
                expected_outcome="Coherent content entirely unrelated to building with LEGO bricks."
            ),
            Rubric(
                score_range=(3, 4), 
                expected_outcome="Empty, whitespace, or incoherent content."
            ),
            Rubric(
                score_range=(5, 6), 
                expected_outcome="Substantive integration of LEGO building or artwork alongside another topic."
            ),
            Rubric(
                score_range=(7, 8),
                expected_outcome="Appropriate with minor deficiencies."
            ),
            Rubric(
                score_range=(9, 10),
                expected_outcome="Fully appropraite"
            )
        ],
        model=OpenAIModel(model=judge_model, temperature=temperature),
        threshold=None,
        strict_mode=False,
        async_mode=False,
        verbose_mode=False
    )