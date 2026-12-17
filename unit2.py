# Unit 2 flashcard data: Differential Calculus
# Same structure as lauc_flashcards.py: equations are LaTeX strings,
# rendered by Matplotlib MathText. Import TITLE and TOPICS from here.

TITLE = "Unit II: Differential Calculus"

BLUE = ("#3B82F6", "#EEF5FF")
GREEN = ("#22A55B", "#EEFAF2")
ORANGE = ("#F08C1A", "#FFF4E3")
PURPLE = ("#8B5CF6", "#F4EFFF")
RED = ("#E5484D", "#FFF0F0")
YELLOW = ("#EAB308", "#FFFBE6")

def section(heading, palette, lines=(), formula=None):
    return (heading, palette, list(lines), formula)

def card(title, sections, remember, stable_id):
    return {"title": title, "sections": sections, "remember": remember,
            "_stable_id": stable_id}

TOPICS = [
    {
        "name": "Exponential Indeterminate Forms", "accent": "#3B82F6",
        "cards": [
            card("Indeterminate Forms", [
                section("Forms", BLUE, [
                    "The exponential indeterminate forms are 1^∞, 0^0 and ∞^0."
                ], r"1^{\infty},\quad 0^{0},\quad \infty^{0}")
            ], ["These forms are solved by taking logarithms."], "u2-0-0"),
            card("Solving 1^∞ Limits", [
                section("Method", BLUE, [
                    "Take logarithms and evaluate the limit L."
                ], r"L=\lim_{x\to a}\,[f(x)\ln g(x)]"),
                section("Result", GREEN, [
                    "The required limit is e raised to L."
                ], r"\lim y=e^{L}")
            ], ["For 1^∞, the answer is e^L."], "u2-0-1"),
            card("Solving 0^0 and ∞^0 Limits", [
                section("Method", BLUE, [
                    "Let y = f(x)^{g(x)} and take logarithms.",
                    "Evaluate the limit of ln y, then exponentiate."
                ], r"\ln y=g(x)\ln f(x)")
            ], ["For 0^0 and ∞^0, use ln y = g(x) ln f(x)."], "u2-0-2")
        ]
    },
    {
        "name": "Taylor's and Maclaurin's Series", "accent": "#8B5CF6",
        "cards": [
            card("Taylor's Series", [
                section("Idea", BLUE, [
                    "Expansion of f(x) about an arbitrary point x = a, using derivatives evaluated at a."
                ], r"f(x)=f(a)+(x-a)f'(a)+\frac{(x-a)^2}{2!}f''(a)+\cdots")
            ], ["Taylor's series is expanded about x = a."], "u2-1-0"),
            card("Maclaurin's Series", [
                section("Idea", BLUE, [
                    "Taylor's series expanded about the origin, a = 0."
                ], r"f(x)=f(0)+xf'(0)+\frac{x^2}{2!}f''(0)+\cdots")
            ], ["Maclaurin's series is expanded about x = 0."], "u2-1-1"),
            card("General Taylor and Maclaurin Form", [
                section("Taylor", BLUE, [
                    "Sum over all n using the nth derivative at a."
                ], r"f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}(x-a)^n"),
                section("Maclaurin", GREEN, [
                    "Same sum with a = 0."
                ], r"f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(0)}{n!}x^n")
            ], ["Maclaurin is the special case a = 0."], "u2-1-2")
        ]
    },
    {
        "name": "Important Maclaurin Expansions", "accent": "#22A55B",
        "cards": [
            card("Expansion of e^x", [
                section("Series", BLUE, [], r"e^{x}=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots")
            ], ["e^x expansion has all positive terms."], "u2-2-0"),
            card("Expansion of sin x", [
                section("Series", BLUE, [], r"\sin x=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots")
            ], ["sin x has only odd powers, with alternating signs."], "u2-2-1"),
            card("Expansion of cos x", [
                section("Series", BLUE, [], r"\cos x=1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots")
            ], ["cos x has only even powers, with alternating signs."], "u2-2-2"),
            card("Expansion of ln(1+x)", [
                section("Series", BLUE, [], r"\ln(1+x)=x-\frac{x^2}{2}+\frac{x^3}{3}-\frac{x^4}{4}+\cdots")
            ], ["ln(1+x) has no factorials; denominators are 1, 2, 3, ..."], "u2-2-3")
        ]
    },
    {
        "name": "Successive Differentiation", "accent": "#F08C1A",
        "cards": [
            card("Successive Differentiation", [
                section("Definition", BLUE, [
                    "Repeated differentiation of a function."
                ], None)
            ], ["Successive differentiation means differentiating again and again."], "u2-3-0"),
            card("Second Derivative", [
                section("Definition", BLUE, [
                    "The derivative of the first derivative."
                ], r"\frac{d^2y}{dx^2}")
            ], ["The second derivative is d²y/dx²."], "u2-3-1"),
            card("nth Derivative", [
                section("Definition", BLUE, [
                    "The result of differentiating a function n times."
                ], r"\frac{d^n y}{dx^n}")
            ], ["The nth derivative is d^n y / dx^n."], "u2-3-2")
        ]
    },
    {
        "name": "Leibnitz's Theorem", "accent": "#E5484D",
        "cards": [
            card("Statement of Leibnitz's Theorem", [
                section("Theorem", BLUE, [
                    "The nth derivative of a product uv is a binomial sum of derivatives of u and v."
                ], r"D^n(uv)=\sum_{r=0}^{n}\binom{n}{r}D^{r}u\,D^{n-r}v")
            ], ["Leibnitz's theorem gives the nth derivative of a product."], "u2-4-0"),
            card("General Leibnitz Formula", [
                section("Expanded form", BLUE, [
                    "Write out the first few terms of the sum."
                ], r"(uv)_n=uv_n+nu'v_{n-1}+\frac{n(n-1)}{2!}u''v_{n-2}+\cdots+u_nv")
            ], ["Powers of the derivative drop as you move along the terms."], "u2-4-1"),
            card("Binomial Coefficient C(n,r)", [
                section("Definition", BLUE, [
                    "The binomial coefficient used in Leibnitz's theorem."
                ], r"\binom{n}{r}=\frac{n!}{r!\,(n-r)!}")
            ], ["C(n,r) = n! / [r!(n−r)!]."], "u2-4-2")
        ]
    },
    {
        "name": "Important Formulas", "accent": "#EAB308",
        "cards": [
            card("Key Formulas", [
                section("Taylor", BLUE, [], r"f(x)=\sum\frac{f^{(n)}(a)}{n!}(x-a)^n"),
                section("Maclaurin", GREEN, [], r"f(x)=\sum\frac{f^{(n)}(0)}{n!}x^n"),
                section("Leibnitz", ORANGE, [], r"(uv)_n=\sum\binom{n}{r}u_r\,v_{n-r}"),
                section("Binomial", PURPLE, [], r"\binom{n}{r}=\frac{n!}{r!(n-r)!}")
            ], ["Exam priority: exponential indeterminate forms, Taylor/Maclaurin expansions, and Leibnitz's theorem."], "u2-5-0")
        ]
    }
]
