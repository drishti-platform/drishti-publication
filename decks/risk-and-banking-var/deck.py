# Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved.
"""Deck (b): Drishti Risk and Banking VaR. Claims are Facts (checked at the product tags); figures come from the register."""
import os

from _shared import theme as T
from _shared.sources import Fact

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = {
    "title": "Drishti Risk and Banking VaR",
    "stem": "Drishti-Risk-and-Banking-VaR",
    "subject": "Market and counterparty risk as engines, and VaR in the banking application: method, worked numbers, evidence and limits",
    "keywords": "Drishti; Risk; VaR; expected shortfall; banking; explainable",
    "date": "2026-12-29",
    "date_text": "December 2026",
    "audience_line": "For risk heads, quant developers and architects",
    "allowed_numbers": ["2026"],
}

V = "modules/banking/guides/VAR_GUIDE.md"
R = "README.md"
EG = "modules/banking/guides/EXPOSURE_GUIDE.md"
FACTS = [
    Fact("rk-engines", "RK", R, 20, "Market and counterparty risk as engines"),
    Fact("rk-summary", "RK", R, (5, 7), "each figure explained and with its formula workbook"),
    Fact("rk-nohost", "RK", R, 34, "proven without any host by the API's kit"),
    Fact("rk-api", "RK", R, 34, "Every engine here is built on the engine API"),
    Fact("rk-two-files", "RK", R, 41, "A host receives two files"),
    Fact("rk-pins", "RK", R, (44, 45), "installs the two JARs into its own engines folder"),
    Fact("rk-market", "RK", R, 30, "sensitivity ladders, FRTB-SA, the regulatory report, limits"),
    Fact("cs-moved", "BK", V, 830, "causes that add up exactly to the change"),
    Fact("cs-waterfall", "BK", V, 846, "Click a step"),
    Fact("cs-predeal", "BK", EG, 453, "What does this trade do to the counterparty's PFE before I deal?"),
    Fact("cs-verdict", "BK", EG, 495, "the decision (approve, refer, decline)"),
    Fact("rk-quant", "RK", R, 52, "the one home of finance formulas: VaR, ES, backtests, stress windows, exposure and FRTB-SA maths as pure functions over arrays"),
    Fact("rk-quant2", "RK", R, 52, "depends on Drishti Math and the JDK only, never prices"),
    Fact("rk-quant3", "RK", "CHANGELOG.md", 98, "the finance formulas of the VaR, exposure, SIMM and FRTB-SA lines moved out of risk-market and risk-ccr"),
    Fact("rk-stream", "RK", "CHANGELOG.md", 96, "Kept books are built by streaming"),
    Fact("rk-ccr", "RK", R, 31, "the SA-CCR and FVA playgrounds"),
    Fact("rk-nb", "RK", R, 32, "modules with no engine registered"),
    Fact("rk-tck", "RK", R, 70, "answers recorded from Drishti's own figures"),
    Fact("rk-bit", "RK", "CHANGELOG.md", 104, "the default path is unchanged to the bit"),
    Fact("api-bytes", "API", R, (102, 103), "two runs give the same bytes"),
    Fact("bk-app", "BK", R, (13, 15), "two modules on the one Drishti framework"),
    Fact("bk-oneway", "BK", R, (15, 16), "the framework names nothing here"),
    Fact("bk-install", "BK", R, 60, "The application's own folder"),
    Fact("bk-synthetic", "BK", R, 88, "synthetic"),
    Fact("bk-docs", "BK", R, 110, "Documents"),
    Fact("vg-question", "BK", V, 150, "How much could this set of trades lose in one day, at 99% confidence"),
    Fact("vg-any", "BK", V, (154, 155), "Drishti answers it for any set of trades"),
    Fact("vg-reprice", "BK", V, (155, 156), "It never reprices anything"),
    Fact("vg-vectors", "BK", V, (156, 159), "Drishti adds vectors: the vector of a set of trades is the sum of its trades' vectors"),
    Fact("vg-computed", "BK", V, 159, "It is computed when asked, never stored except as a capture"),
    Fact("vg-net", "BK", V, (163, 164), "Longs and shorts net"),
    Fact("vg-notsum", "BK", V, 164, "A desk's VaR is never the sum of its trades' VaRs"),
    Fact("vg-stamp", "BK", V, (166, 167), "An answer names the vector table's data version, the batch id, the scenario set"),
    Fact("vg-k99", "BK", V, 181, "α = 99%: the 6th worst"),
    Fact("vg-k975", "BK", V, 182, "α = 97.5%: the mean of the 13 worst"),
    Fact("vg-hand-setup", "BK", V, (195, 196), "every step can be checked by hand"),
    Fact("vg-hand-var", "BK", V, 212, "minus the 2nd worst: −v[4] | 6"),
    Fact("vg-hand-es", "BK", V, 213, "−(−7 − 6) / 2 | 6.5"),
    Fact("vg-hand-sum", "BK", V, 219, "their sum | 1.2632 + 4.7368 | 6 = the VaR"),
    Fact("vg-desks", "BK", V, (265, 281), "Their VaRs add up to 367.9 million; the bank's is 112.0 million"),
    Fact("vg-credit", "BK", V, (280, 281), "The credit desk alone has a larger VaR than the bank"),
    Fact("vg-parts", "BK", V, 250, "diversification 18,060,250"),
    Fact("vg-backtest", "BK", V, 251, "backtest amber"),
    Fact("vg-rates", "BK", V, 286, "DESK:RATES by book VaR 74,633,680"),
    Fact("vg-rates-add", "BK", V, 294, "The components add up to the desk's VaR to the dollar"),
    Fact("vg-rates-hedge", "BK", V, (295, 296), "incremental VaR is negative"),
    Fact("vg-sm", "BK", V, (3469, 3470), "Smoothed is a per-view choice, never stored and never official"),
    Fact("vg-sm-weights", "BK", V, 3479, "the weights are 32 : 16 : 8 : 4 : 2 : 1 over 63"),
    Fact("vg-sm-example", "BK", V, 3487, "3720 / 63 = 59.047619 (standard 50)"),
    Fact("vg-sm-refuse", "BK", V, (3496, 3497), "A decay outside 0.20 to 0.80, or not a number, is refused in words (400) and never clamped"),
    Fact("vg-sm-key", "BK", V, (3497, 3498), "a standard and a smoothed answer never share a cache entry"),
    Fact("vg-sm-comp", "BK", V, 3496, "ES, component ES and the parametric figures are unchanged"),
    Fact("vg-sm-page", "BK2", V, 3503, "(beside Parametric) is Standard or Smoothed"),
    Fact("vg-sm-badge", "BK2", "CHANGELOG.md", 301, "Smoothed — not the official VaR"),
    Fact("vg-sm-screen", "BK", V, 3505, "the VaR 99% figure of the Rates desk is 86.51m against 74.63m on Standard"),
    Fact("vg-pv-fit", "BK", V, (1032, 1033), "the normal distribution fitted to the scope's own scenario P&L vector"),
    Fact("vg-pv-never", "BK", V, (1036, 1037), "cross-check, never the official VaR"),
    Fact("vg-pv-hist", "BK", V, (1036, 1037), "limits, limit use, backtesting, official records and regulatory reports stay historical"),
    Fact("vg-pv-z", "BK", V, 4027, "2.3263 at 99%"),
    Fact("vg-pv-pos", "BK", V, 4070, "Positive: the scenario tail is heavier than the normal predicts"),
    Fact("vg-pv-onestat", "BK", V, 4072, "so one extreme day moves it"),
    Fact("vg-pv-bank", "BK", V, 6835, "parametric VaR 122,130,910 USD = z·σ − μ = 2.3263 × 53,901,012 − (3,261,595)"),
    Fact("vg-pv-read", "BK", V, 6855, "a negative gap of −10,089,265 (−8.3%)"),
    Fact("vg-pv-milder", "BK", V, 6856, "the bank's worst days were milder than a normal with the same σ predicts"),
    Fact("vg-mem", "BK", V, 4999, "0.72 GB a date on average"),
    Fact("vg-mem-formula", "BK", V, 4997, "0.77 GB a book"),
    Fact("vg-nb-age", "BK", V, 3538, "age-weighted and filtered methods"),
    Fact("vg-nb-dgv", "BK", V, 4001, "Delta-gamma-vega VaR (sensitivities times factor shocks, beside full revaluation) is not built"),
    Fact("vg-closed", "BK", V, 2059, "VaR is closed by default: a role that opens the vector kind and has no entry under drishti.var.access sees no node"),
    Fact("bk-ahead", "BK", "RELEASE_NOTES.md", 14, "On a cluster each date is built by one member"),
    Fact("vg-nb-factor", "BK", V, 4005, "Statistical factor VaR (drivers estimated from scenario P&L) is not built"),
]


def build(d):
    img = lambda n: os.path.join(HERE, "img", n)
    d.title("Drishti Risk and Banking VaR", "Market and counterparty risk as engines, for any host", facts=["rk-engines"],
            tagline="VaR you can explain, and what is not built")
    d.summary([
        ("What it answers", "How much a set of trades could lose in one day at {fig:F-VAR-CONF-99} confidence, and where the loss comes from; "
                            "for any set, computed when asked."),
        ("How", "An upstream batch delivers a P&L vector per trade over {fig:F-VAR-SCENARIOS} scenario days. Drishti adds vectors "
                "and reads the tail. It never reprices."),
        ("What is official", "Historical VaR and ES. Smoothed and parametric figures are cross-checks, never official."),
        ("What is proven", "Built and tested with no host, by the engine kit and recorded cases; every answer names its data."),
        ("What is not built", "Age-weighted and filtered methods, delta-gamma-vega VaR, statistical factor VaR, liquidity and climate engines.",
         "NOT BUILT"),
    ], ["vg-question", "vg-vectors", "vg-pv-never", "rk-nohost", "vg-nb-age", "vg-sm"],
        "Five questions: what it answers, how, what is official, what is proven, what is not built.")
    d.chapter_opener("01", "Why", "Why: VaR for any scope, from a vector per trade, and risk as engines on a platform not about banking.")
    d.two_col("VaR for any set of trades, computed when asked",
              ("The question", ["How much could this set of trades lose in one day, at {fig:F-VAR-CONF-99} confidence, and where does the loss come from?",
                                "Any set: the bank, an entity, a desk, a book, a position, one trade, a basket, a rule, or a union, difference or intersection."]),
              ("How Drishti answers", ["It never reprices anything.",
                                       "An upstream risk batch delivers, per trade, a P&L vector: one value for each of {fig:F-VAR-SCENARIOS} scenario days.",
                                       "The answer is computed when asked, never stored except as a capture."]),
              ["vg-question", "vg-any", "vg-reprice", "vg-vectors", "vg-computed"])
    d.two_col("Risk as engines, on a platform that is not about banking",
              ("Drishti Risk", ["Two engine JARs over a shared risk kernel: market risk and counterparty credit risk.",
                                "Built and proven without any host: it compiles against the engine API, which needs only a JDK.",
                                "The engine kit runs on a laptop: hand-written cases and recorded results; two runs give the same bytes, and adding the smoothed rule changed nothing else."]),
              ("Drishti Banking", ["The banking application: two modules on the one Drishti framework.",
                                   "It pins the Risk engines and installs the two JARs into its own folder.",
                                   "Dependencies run one way: the framework names nothing of Banking."]),
              ["rk-two-files", "rk-api", "rk-nohost", "rk-tck", "rk-bit", "api-bytes", "bk-app", "rk-pins", "bk-oneway"])
    d.chapter_opener("02", "How it works", "How it works: add the vectors, read the tail, then the measures and their cross-checks.")
    d.flow("Add the vectors, then read the tail", [
        ("A vector a trade", "{fig:F-VAR-SCENARIOS} values: the P&L the trade would make on each scenario day."),
        ("Add", "A set's vector is the sum of its trades' vectors, element by element."),
        ("Read the tail", "VaR {fig:F-VAR-CONF-99}: the {fig:F-VAR-K99} worst of {fig:F-VAR-SCENARIOS}. ES {fig:F-VAR-CONF-ES}: the mean of the {fig:F-VAR-K975} worst."),
    ], ["vg-vectors", "vg-k99", "vg-k975", "vg-net", "vg-notsum"],
        note=["Longs and shorts net: the vectors cancel before the quantile is taken.",
              "A desk's VaR is never the sum of its trades' VaRs; the screens show the diversification instead."], box_h=2.5)
    d.table_slide("By hand: ten scenarios", ["Figure", "How it is read", "Value"], [
        ["**VaR**", "minus the second worst P&L of the book", "{fig:F-VAR-HAND-VAR}"],
        ["**ES**", "minus the mean of the two worst", "{fig:F-VAR-HAND-ES}"],
        ["**Component VaR, first position**", "minus its mean P&L on the tail days, scaled so the parts add up", "{fig:F-VAR-HAND-C1}"],
        ["**Component VaR, second position**", "the same rule", "{fig:F-VAR-HAND-C2}"],
        ["**Their sum**", "equals the VaR", "{fig:F-VAR-HAND-C1} + {fig:F-VAR-HAND-C2} = {fig:F-VAR-HAND-VAR}"],
    ], [3.9, 5.2, 3.03], ["vg-hand-setup", "vg-hand-var", "vg-hand-es", "vg-hand-sum"],
        below="A book of two positions over ten scenarios, at a coarse level so that rank two is the VaR; real vectors have {fig:F-VAR-SCENARIOS} values.",
        size=16)
    d.table_slide("Components add up; a hedge shows as a negative", ["Rates desk, by book", "Component VaR"], [
        ["First book", "{fig:F-VAR-RATES-C1}"], ["Second book", "{fig:F-VAR-RATES-C2}"], ["Third book", "{fig:F-VAR-RATES-C3}"],
        ["**The desk's VaR**", "**{fig:F-VAR-RATES-VAR}**"],
    ], [5.5, 3.5], ["vg-rates", "vg-rates-add", "vg-rates-hedge"],
        below="The components add up to the desk's VaR to the dollar. The first book's incremental VaR is negative, {fig:F-VAR-RATES-INCR1}: "
              "take it out and the desk's VaR rises, so at the margin it hedges the other two.", size=18)
    d.code("The smoothed tail point",
           "smoothed VaR = Σ λ^j · L(k − j)  /  Σ λ^j\n\nj runs over the tail days\nending at the VaR day\n\nL(r) = the loss at rank r\n(rank one is the worst)",
           ["vg-sm", "vg-sm-weights", "vg-sm-example"],
           side=["Over the {fig:F-SM-WINDOW} tail days ending at the VaR day, with decay λ = {fig:F-SM-DECAY}.",
                 "The weights are {fig:F-SM-WEIGHTS}: the VaR day weighs {fig:F-SM-SHARE}.",
                 "Worked example: smoothed {fig:F-SM-EXAMPLE} against the standard {fig:F-SM-STD}.",
                 "A per-view choice: never stored, never official."], code_w=6.0, size=15)
    d.image_side("Smoothed, as it behaves", img("18-smoothed-tail-point.jpg"),
                 "The market-risk cube with the tail point set to Smoothed, for the rates desk of the demo bank",
                 "The market-risk lens, Tail point set to Smoothed. Synthetic data.",
                 ["Decay from {fig:F-SM-RANGE}; a value outside is refused in words, never clamped.",
                  "Its own cache key: a standard and a smoothed answer never share an entry.",
                  "Components add up to the smoothed VaR; ES and the parametric figures are unchanged.",
                  "On the VaR page, the market-risk lens and the Playground; the Tail point selector sits beside Parametric, and the badge reads Smoothed — not the official VaR. The rates desk reads {fig:F-SM-SCREEN-S} against {fig:F-SM-SCREEN-STD} on Standard."],
                 ["vg-sm-refuse", "vg-sm-key", "vg-sm-comp", "vg-sm-screen", "vg-sm-page", "vg-sm-badge", "bk-synthetic"], img_w=7.0, side_size=16)
    d.image_side("The fat-tail gap on the demo bank", img("01-bank-parametric.jpg"),
                 "The Drishti VaR explorer for the demo bank with parametric VaR, the normal curve and the fat-tail gap",
                 "The explorer with Parametric on. Synthetic data.",
                 ["A cross-check, never the official figure: a normal distribution fitted to the scope's own scenario P&L vector; limits, backtests and reports stay historical.",
                  "Historical {fig:F-VAR-BANK}; parametric {fig:F-PV-VAR} = {fig:F-PV-Z99} × {fig:F-PV-SIGMA} − {fig:F-PV-MU}.",
                  "The gap is {fig:F-PV-GAP} ({fig:F-PV-GAP-PCT}): negative here, the bank's worst days were milder than a normal with the same σ predicts.",
                  "Positive means the tail is heavier than the normal predicts. One extreme day moves the gap."],
                 ["vg-pv-fit", "vg-pv-never", "vg-pv-hist", "vg-pv-z", "vg-pv-bank", "vg-pv-read", "vg-pv-milder", "vg-pv-pos", "vg-pv-onestat"], img_w=6.3, side_size=15)
    d.cards("Exposure and FRTB-SA on the same pattern", [
        ("Market risk engine", "Historical and parametric VaR and ES, backtesting, currencies and scenario FX, intraday overlay, what-if on supplied vectors, system baskets, sensitivity ladders, FRTB-SA, the regulatory report, limits."),
        ("Counterparty risk engine", "Exposure from supplied simulator paths (EE, EPE, EEPE, PFE), netting and collateral, pre-deal check, what-if paths, the official exposure, the SA-CCR and FVA playgrounds."),
        ("Drishti Quant", "One home for the finance formulas, pure functions over arrays that never price; every figure is explained, with its formula workbook, on one shared risk kernel."),
    ], ["rk-market", "rk-ccr", "rk-summary", "rk-quant", "rk-quant2", "rk-quant3", "rk-stream"], card_h=3.6)
    d.chapter_opener("03", "Evidence", "Evidence: the demo bank, proof without a host, and memory at scale.")
    s = d.content("The demo bank: {fig:F-VAR-DESKS-N} desks", ["vg-desks", "vg-credit", "vg-parts", "bk-synthetic"])
    rows = [[n, "{fig:F-VAR-DESK-%s}" % n] for n in ["COMM", "CREDIT", "EQD", "FI", "FX", "INFL", "MM", "RATES", "SFT", "STRUCT"]]
    s.table(T.MARGIN, 1.8, 4.8, ["Desk", "VaR"], rows, [2.2, 2.6], size=13, max_h=4.8)
    s.text(5.9, 1.85, 6.8, 4.7, [
        "The desks' VaRs add up to {fig:F-VAR-DESKS-SUM}; the bank's is {fig:F-VAR-BANK-M}.",
        "Across the two divisions, diversification is {fig:F-VAR-DIVERS}.",
        "The credit desk alone has a larger VaR than the bank: other desks gain on its worst days.",
        "All data is synthetic."], size=T.PT_BODY, bullet=True, space_after=10, count_bullets=True, name="Bank bullets")
    d.tiles("Memory at {fig:F-MEM-POS} positions", [
        ("positions in the test", "{fig:F-MEM-POS}"),
        ("Java heap allowed", "{fig:F-MEM-HEAP}"),
        ("one book, by formula", "{fig:F-MEM-FORMULA}"),
        ("heap after collection, first date", "{fig:F-MEM-A}"),
        ("heap after collection, second date", "{fig:F-MEM-B}"),
        ("heap a date, on average", "{fig:F-MEM-AVG}"),
    ], ["vg-mem", "vg-mem-formula"], cols=3,
        caption="Measured on a single server with two dates open. The formula predicted {fig:F-MEM-FORMULA} a book; the measured average is {fig:F-MEM-AVG} a date.")
    d.two_col("Case: the rates desk's VaR is higher than yesterday",
              ("The situation", ["The head of a desk sees VaR up on the day and asks why before the morning meeting.",
                                 "The answer has to add up, not only point at a likely cause."]),
              ("How Drishti answers", ["Explain opens at Why it moved: causes that add up exactly to the change, and who drove each one.",
                                       "The waterfall comes first; click a step and its biggest contributors are listed in plain words.",
                                       "The formula, the inputs and the checks are folded below for an audit."]),
              ["cs-moved", "cs-waterfall"], "Generic case on the synthetic demo data.")
    d.two_col("Case: may we take this trade on?",
              ("The situation", ["A trader wants to deal with a counterparty that is already near its limit.",
                                 "The question is what this trade does to the counterparty's exposure before it is done."]),
              ("How Drishti answers", ["A pre-deal check adds the trade to the counterparty's netting set and computes the exposure again.",
                                       "It shows the limit use before and after and a verdict: approve, refer or decline.",
                                       "The same Explain control opens the formula behind every figure."]),
              ["cs-predeal", "cs-verdict"], "Generic case on the synthetic demo data.")
    d.chapter_opener("04", "Operating it", "Operating it: installing, and what every answer carries.")
    d.cards("Installing and controls", [
        ("Two engine JARs", "A host copies one JAR for each engine into its engine folder."),
        ("One folder, one file", "The banking install touches its own folder and one settings file, never the framework install."),
        ("Every answer is stamped", "It names its data version, the batch, the scenario set and the position rules; a capture keeps the vector."),
        ("Backtest on the headline", "The bank's headline carries its backtest result as a zone."),
        ("Closed by default", "A role that opens VaR sees no node until the site gives it its nodes."),
        ("VaR dates built ahead", "On a server the window of VaR dates is built ahead, and on a cluster each date is built by one member."),
    ], ["rk-two-files", "bk-install", "vg-stamp", "vg-backtest", "vg-closed", "bk-ahead"], cols=3, card_h=2.2)
    d.chapter_opener("05", "Roadmap", "Roadmap: what is not built, said plainly.")
    s = d.content("Not built", ["vg-nb-age", "vg-nb-dgv", "vg-nb-factor", "rk-nb"])
    items = [("NOT BUILT", "Age-weighted and filtered methods."), ("NOT BUILT", "Delta-gamma-vega VaR on request."),
             ("NOT BUILT", "Statistical factor VaR, estimated from scenario P&L."),
             ("NOT BUILT", "Liquidity and climate engines: modules with no registered engine.")]
    y = 1.95
    for pill, txt in items:
        s.pill(pill, T.MARGIN, y + 0.07)
        s.text(2.2, y, 10.5, 0.5, txt, size=20, anchor="m", name="Roadmap item")
        y += 0.85
    d.chapter_opener("A", "Appendix", "Appendix: how the numbers were derived, and related documents.")
    d.derivation(facts=["vg-k99", "vg-sm-weights", "vg-pv-bank", "vg-mem"])
    d.related(["The VaR guide (the method, worked numbers, the explorer and the playground)", "The exposure guide", "The FRTB-SA guide",
               "The regulatory VaR reporting guide", "The Drishti Risk README",
               "The deck Drishti Platform Overview"], ["bk-docs"])
