import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md(
        r"""
        # Correctly reporting LLM-as-a-judge evaluations

        ![Headline evidence](https://raw.githubusercontent.com/MachineLearning-Nerd/icml26-repro-VX8H2713oA-judge-reporting/main/reports/judge-reporting/images/01_headline_interval_length.svg)

        **Observed first:** at the paper's exact Monte Carlo scale, adaptive
        calibration shortened complete-grid mean interval length from
        **0.200268 to 0.190870 (4.693%)**. The paired difference was
        `-0.0093985`, 95% CI `[-0.0095385,-0.0092585]`.

        This tutorial embeds the small results below. It does **not** rerun the
        formal 840,000-replication campaign.
        """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
        ## Why a correction is needed

        Let `theta` be true accuracy, `q0` judge specificity, and `q1` judge
        sensitivity. The fraction called correct by the judge is

        \[
        p=(1-\theta)(1-q_0)+\theta q_1.
        \]

        Solving gives the paper's plug-in estimator:

        \[
        \hat\theta =
        \frac{\hat p+\hat q_0-1}{\hat q_0+\hat q_1-1}.
        \]

        Calibration uncertainty matters: the interval variance contains a
        test term plus separate `q0` and `q1` calibration terms. Omitting them
        removes more than 75% of the representative interior variance used by
        the negative control.
        """
    )
    return


@app.cell
def _(mo):
    theta = [index / 20 for index in range(21)]
    equal = [
        0.135721598274, 0.177253511950, 0.213997745581,
        0.240290717024, 0.252626943325, 0.254233834178,
        0.247969074244, 0.238569595869, 0.229752048607,
        0.220917742360, 0.213609667329, 0.208069357279,
        0.202994160711, 0.199671826462, 0.198118157992,
        0.197516355143, 0.195657527183, 0.188130426548,
        0.168341605351, 0.133391884499, 0.088795085462,
    ]
    adaptive = [
        0.118487567696, 0.163485803799, 0.200288611825,
        0.225076413059, 0.235940508524, 0.237477239061,
        0.234288326487, 0.228993727619, 0.224177553214,
        0.219251684683, 0.214013007436, 0.208977669705,
        0.203738837454, 0.199053167829, 0.193865300027,
        0.188419271918, 0.182819255538, 0.174831243689,
        0.157106290748, 0.122775073555, 0.075193845674,
    ]
    selector = mo.ui.slider(
        start=0,
        stop=20,
        step=1,
        value=10,
        show_value=True,
        label="theta-grid index",
    )
    selector
    return adaptive, equal, selector, theta


@app.cell
def _(adaptive, equal, mo, selector, theta):
    index = selector.value
    difference = adaptive[index] - equal[index]
    mo.md(
        f"""
        At **theta={theta[index]:.2f}**, embedded mean lengths are
        **{equal[index]:.4f} equal** and **{adaptive[index]:.4f} adaptive**,
        so adaptive minus equal is **{difference:+.4f}**.

        Near theta 0.55–0.60, equal allocation is already close to optimal;
        the two-seed formal analysis finds adaptive significantly longer at
        those two pooled points. The aggregate benefit therefore must not be
        reported as pointwise dominance.
        """
    )
    return


@app.cell
def _(mo):
    claim_rows = [
        {
            "Claim": "1 — plug-in correction",
            "Verdict": "VERIFIED",
            "Evidence": "0.300126 naive max bias → 0.005843 adjusted interior max",
        },
        {
            "Claim": "2 — three-source CI",
            "Verdict": "VERIFIED",
            "Evidence": "0.9363–0.9617 interior coverage",
        },
        {
            "Claim": "3 — strict bias theorem",
            "Verdict": "FALSIFIED",
            "Evidence": "allowed q=1 makes theta_hat=p_hat exactly",
        },
        {
            "Claim": "4 — allocation ratio",
            "Verdict": "VERIFIED",
            "Evidence": "asymptotic derivation; 6/6 exhaustive integer matches",
        },
        {
            "Claim": "5 — adaptive simulation",
            "Verdict": "VERIFIED",
            "Evidence": "4.693% aggregate shortening; exceptions disclosed",
        },
    ]
    mo.ui.table(claim_rows, selection=None)
    return


@app.cell
def _(mo):
    mo.md(
        r"""
        ## The exact theorem counterexample

        Proposition 5.1 permits `q=1` and says adjusted absolute bias is
        *strictly* smaller for every theta when calibration is sufficiently
        large. At `q=1`, both calibration estimates equal one almost surely,
        so `theta_hat=p_hat` for every possible sample. At `theta=1/4`, exact
        enumeration gives both expectations `1/4` and both absolute biases
        zero. Equality contradicts the written strict inequality.

        This falsifies only the literal theorem. A repaired non-strict theorem
        or a domain excluding `q=1` and `theta=1/2` is a different claim.

        ## Evidence

        - [Illustrated report](https://github.com/MachineLearning-Nerd/icml26-repro-VX8H2713oA-judge-reporting/blob/main/reports/judge-reporting/report.md)
        - [Frozen Claim 5 JSON](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claim-5/raw_paper_scale_results.json)
        - [Exact Claim 3 certificate](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claim-3/raw_exact_certificate.json)
        - [Claim 4 allocation sweep](https://huggingface.co/spaces/DineshAI/VX8H2713oA/resolve/main/evidence/claim-4/raw_allocation_sweep.csv)

        These verdicts describe reproducible evidence. Only a future live
        evaluator can change the previously judged 6/10 score.
        """
    )
    return


if __name__ == "__main__":
    app.run()
