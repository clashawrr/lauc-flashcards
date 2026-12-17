# unit2.py: only the Unit 2 study content. main.py reads it and draws the screens.
#
# How it is arranged (same layout as unit3.py and unit4.py):
#   TITLE  = name of the unit
#   TOPICS = list of topics; each topic has a name, a colour and a list of cards
#   card   = title, sections (numbered boxes) and "remember" points
#   section = heading, colour, points (bullet lines) and formula ("" means none)
# Colours you can use: blue, green, orange, purple, red, yellow
#
# Formulas are written in LaTeX (raw strings) and drawn by main.py with Matplotlib MathText.
# In plain text lines, x^{2}, a_{12} and 1^{∞} are shown as superscripts and subscripts.

TITLE = "Unit II: Differential Calculus"

TOPICS = [
    {
        "name": "Exponential Indeterminate Forms",
        "colour": "blue",
        "cards": [
            {
                "title": "Indeterminate Forms",
                "sections": [
                    {
                        "heading": "Forms",
                        "colour": "blue",
                        "points": ["The exponential indeterminate forms are 1^{∞}, 0^{0} and ∞^{0}.", "These forms are solved by taking logarithms."],
                        "formula": r"1^{\infty},\quad 0^{0},\quad \infty^{0}",
                    },
                ],
                "remember": ["Take logarithms, evaluate the limit, then exponentiate."],
            },
            {
                "title": "Solving 1^{∞} Limits",
                "sections": [
                    {
                        "heading": "Method",
                        "colour": "blue",
                        "points": ["Take logarithms and evaluate the limit L."],
                        "formula": r"L=\lim_{x\to a}\,[f(x)\,\ln g(x)]",
                    },
                    {
                        "heading": "Result",
                        "colour": "green",
                        "points": ["The required limit is e raised to L."],
                        "formula": r"\lim y=e^{L}",
                    },
                ],
                "remember": ["For 1^{∞}, the answer is e^{L}."],
            },
            {
                "title": "Solving 0^{0} and ∞^{0} Limits",
                "sections": [
                    {
                        "heading": "Method",
                        "colour": "blue",
                        "points": ["Let y = f(x)^{g(x)} and take logarithms.", "Evaluate the limit of ln y, then exponentiate."],
                        "formula": r"\ln y=g(x)\,\ln f(x)",
                    },
                ],
                "remember": ["For 0^{0} and ∞^{0}, use ln y = g(x) ln f(x)."],
            },
        ],
    },
    {
        "name": "Taylor's and Maclaurin's Series",
        "colour": "purple",
        "cards": [
            {
                "title": "Taylor's Series",
                "sections": [
                    {
                        "heading": "Idea",
                        "colour": "blue",
                        "points": ["Expansion of f(x) about an arbitrary point x = a, using derivatives evaluated at a."],
                        "formula": r"f(x)=f(a)+(x-a)f'(a)+\frac{(x-a)^{2}}{2!}f''(a)+\cdots",
                    },
                ],
                "remember": ["Taylor's series is expanded about x = a."],
            },
            {
                "title": "Maclaurin's Series",
                "sections": [
                    {
                        "heading": "Idea",
                        "colour": "blue",
                        "points": ["Taylor's series expanded about the origin, a = 0."],
                        "formula": r"f(x)=f(0)+xf'(0)+\frac{x^{2}}{2!}f''(0)+\cdots",
                    },
                ],
                "remember": ["Maclaurin's series is expanded about x = 0."],
            },
            {
                "title": "General Taylor and Maclaurin Form",
                "sections": [
                    {
                        "heading": "Taylor",
                        "colour": "blue",
                        "points": ["Sum over all n using the nth derivative at a."],
                        "formula": r"f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}(x-a)^{n}",
                    },
                    {
                        "heading": "Maclaurin",
                        "colour": "green",
                        "points": ["Same sum with a = 0."],
                        "formula": r"f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(0)}{n!}\,x^{n}",
                    },
                ],
                "remember": ["Maclaurin is the special case a = 0."],
            },
        ],
    },
    {
        "name": "Important Maclaurin Expansions",
        "colour": "green",
        "cards": [
            {
                "title": "Expansion of e^{x}",
                "sections": [
                    {
                        "heading": "Series",
                        "colour": "blue",
                        "points": [],
                        "formula": r"e^{x}=1+x+\frac{x^{2}}{2!}+\frac{x^{3}}{3!}+\cdots",
                    },
                ],
                "remember": ["The e^{x} expansion has all positive terms."],
            },
            {
                "title": "Expansion of sin x",
                "sections": [
                    {
                        "heading": "Series",
                        "colour": "blue",
                        "points": [],
                        "formula": r"\sin x=x-\frac{x^{3}}{3!}+\frac{x^{5}}{5!}-\cdots",
                    },
                ],
                "remember": ["sin x has only odd powers, with alternating signs."],
            },
            {
                "title": "Expansion of cos x",
                "sections": [
                    {
                        "heading": "Series",
                        "colour": "blue",
                        "points": [],
                        "formula": r"\cos x=1-\frac{x^{2}}{2!}+\frac{x^{4}}{4!}-\cdots",
                    },
                ],
                "remember": ["cos x has only even powers, with alternating signs."],
            },
            {
                "title": "Expansion of ln(1+x)",
                "sections": [
                    {
                        "heading": "Series",
                        "colour": "blue",
                        "points": [],
                        "formula": r"\ln(1+x)=x-\frac{x^{2}}{2}+\frac{x^{3}}{3}-\frac{x^{4}}{4}+\cdots",
                    },
                ],
                "remember": ["ln(1+x) has no factorials; denominators are 1, 2, 3, ..."],
            },
        ],
    },
    {
        "name": "Successive Differentiation",
        "colour": "orange",
        "cards": [
            {
                "title": "Successive Differentiation",
                "sections": [
                    {
                        "heading": "Definition",
                        "colour": "blue",
                        "points": ["Repeated differentiation of a function."],
                        "formula": "",
                    },
                ],
                "remember": ["Successive differentiation means differentiating again and again."],
            },
            {
                "title": "Second Derivative",
                "sections": [
                    {
                        "heading": "Definition",
                        "colour": "blue",
                        "points": ["The derivative of the first derivative."],
                        "formula": r"\frac{d^{2}y}{dx^{2}}",
                    },
                ],
                "remember": ["The second derivative is d^{2}y/dx^{2}."],
            },
            {
                "title": "nth Derivative",
                "sections": [
                    {
                        "heading": "Definition",
                        "colour": "blue",
                        "points": ["The result of differentiating a function n times."],
                        "formula": r"\frac{d^{n}y}{dx^{n}}",
                    },
                ],
                "remember": ["The nth derivative is d^{n}y/dx^{n}."],
            },
        ],
    },
    {
        "name": "Leibnitz's Theorem",
        "colour": "red",
        "cards": [
            {
                "title": "Statement of Leibnitz's Theorem",
                "sections": [
                    {
                        "heading": "Theorem",
                        "colour": "blue",
                        "points": ["The nth derivative of a product uv is a binomial-type sum of derivatives of u and v."],
                        "formula": r"D^{n}(uv)=\sum_{r=0}^{n}C(n,r)\,D^{r}u\cdot D^{n-r}v",
                    },
                ],
                "remember": ["Leibnitz's theorem gives the nth derivative of a product."],
            },
            {
                "title": "General Leibnitz Formula",
                "sections": [
                    {
                        "heading": "Expanded form",
                        "colour": "blue",
                        "points": ["Write out the first few terms of the sum."],
                        "formula": r"(uv)_{n}=uv_{n}+nu'v_{n-1}+\frac{n(n-1)}{2!}u''v_{n-2}+\cdots+u_{n}v",
                    },
                ],
                "remember": ["The power of each derivative of u falls as the power of each derivative of v rises."],
            },
            {
                "title": "Binomial Coefficient C(n,r)",
                "sections": [
                    {
                        "heading": "Definition",
                        "colour": "blue",
                        "points": ["The binomial coefficient used in Leibnitz's theorem."],
                        "formula": r"C(n,r)=\frac{n!}{r!\,(n-r)!}",
                    },
                ],
                "remember": ["C(n,r) = n! / [r!(n-r)!]."],
            },
        ],
    },
    {
        "name": "Important Formulas",
        "colour": "yellow",
        "cards": [
            {
                "title": "Key Formulas",
                "sections": [
                    {
                        "heading": "Taylor",
                        "colour": "blue",
                        "points": [],
                        "formula": r"f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}(x-a)^{n}",
                    },
                    {
                        "heading": "Maclaurin",
                        "colour": "green",
                        "points": [],
                        "formula": r"f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(0)}{n!}\,x^{n}",
                    },
                    {
                        "heading": "Leibnitz",
                        "colour": "orange",
                        "points": [],
                        "formula": r"D^{n}(uv)=\sum_{r=0}^{n}C(n,r)\,D^{r}u\cdot D^{n-r}v",
                    },
                    {
                        "heading": "Binomial coefficient",
                        "colour": "purple",
                        "points": [],
                        "formula": r"C(n,r)=\frac{n!}{r!\,(n-r)!}",
                    },
                ],
                "remember": ["Exam priority: exponential indeterminate forms, Taylor/Maclaurin expansions, and Leibnitz's theorem."],
            },
        ],
    },
]
