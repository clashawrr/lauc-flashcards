# unit2.py: only the Unit 2 study content. main.py reads it and draws the screens.
#
# How it is arranged:
#   TITLE  = name of the unit
#   TOPICS = list of topics; each topic has a name, a colour and a list of cards
#   card   = title, sections (numbered boxes) and "remember" points
#   section = heading, colour, points (bullet lines) and formula ("" means none)
# Colours you can use: blue, green, orange, purple, red, yellow
# [ ] holds a list, { } holds label: value pairs, and commas separate items.

TITLE = "Unit 2: Matrices-II (Eigen Values and Eigen Vectors)"

TOPICS = [
    # ---------- Topic: Core Definitions ----------
    {
        "name": "Core Definitions",
        "colour": "blue",
        "cards": [
            {
                "title": "Eigen Relation",
                "sections": [
                    {
                        "heading": "Equation",
                        "colour": "blue",
                        "points": ["For Y = AX, if Y = λX (same direction as X, scaled by λ), then AX = λX."],
                        "formula": "(A − λI)X = 0",
                    },
                    {
                        "heading": "Meaning",
                        "colour": "green",
                        "points": ["A only stretches or shrinks X, and does not change its direction."],
                        "formula": "",
                    },
                ],
                "remember": ["Eigen relation: AX = λX."],
            },
            {
                "title": "Trivial vs Non-Trivial Solution",
                "sections": [
                    {
                        "heading": "Condition",
                        "colour": "blue",
                        "points": ["(A − λI)X = 0 has a non-zero solution X ≠ 0 if and only if the coefficient matrix is singular."],
                        "formula": "|A − λI| = 0",
                    },
                ],
                "remember": ["Non-trivial solution needs |A − λI| = 0."],
            },
            {
                "title": "Characteristic Matrix and Polynomial",
                "sections": [
                    {
                        "heading": "Characteristic matrix",
                        "colour": "blue",
                        "points": ["The matrix (A − λI)."],
                        "formula": "",
                    },
                    {
                        "heading": "Characteristic polynomial",
                        "colour": "green",
                        "points": ["Degree-n polynomial from expanding |A − λI| for an n × n matrix A."],
                        "formula": "P(λ) = (−1)ⁿ [λⁿ − α₁λⁿ⁻¹ + α₂λⁿ⁻² + ... + (−1)ⁿ αₙ]",
                    },
                ],
                "remember": ["Characteristic polynomial has degree n."],
            },
            {
                "title": "Characteristic Equation and Eigenvalues",
                "sections": [
                    {
                        "heading": "Equation",
                        "colour": "blue",
                        "points": ["Setting the characteristic polynomial to zero gives the characteristic equation."],
                        "formula": "|A − λI| = 0",
                    },
                    {
                        "heading": "Roots",
                        "colour": "green",
                        "points": ["Roots λ₁, λ₂, ..., λₙ are the eigenvalues.", "Also called characteristic roots or latent values."],
                        "formula": "λⁿ − α₁λⁿ⁻¹ + α₂λⁿ⁻² + ... + αₙ = 0",
                    },
                ],
                "remember": ["Eigenvalues are the roots of the characteristic equation."],
            },
            {
                "title": "Eigenvectors",
                "sections": [
                    {
                        "heading": "Definition",
                        "colour": "blue",
                        "points": ["A non-zero column vector X (n × 1) such that AX = λX for some scalar λ."],
                        "formula": "AX = λX",
                    },
                    {
                        "heading": "From the matrix equation",
                        "colour": "green",
                        "points": ["Non-trivial solutions of (A − λI)X = 0 give the eigenvectors for each λ."],
                        "formula": "",
                    },
                ],
                "remember": ["Eigenvector is never the zero vector."],
            },
        ],
    },
    # ---------- Topic: Properties of Eigenvalues ----------
    {
        "name": "Properties of Eigenvalues",
        "colour": "purple",
        "cards": [
            {
                "title": "Triangular and Diagonal Matrices",
                "sections": [
                    {
                        "heading": "Rule",
                        "colour": "blue",
                        "points": ["For upper triangular, lower triangular, or diagonal matrices, the eigenvalues are the main diagonal elements."],
                        "formula": "",
                    },
                ],
                "remember": ["Triangular matrix: read eigenvalues off the diagonal."],
            },
            {
                "title": "Trace and Sum of Eigenvalues",
                "sections": [
                    {
                        "heading": "Relation",
                        "colour": "green",
                        "points": ["Trace of A equals the sum of its eigenvalues."],
                        "formula": "Trace(A) = a₁₁ + a₂₂ + ... + aₙₙ = λ₁ + λ₂ + ... + λₙ",
                    },
                ],
                "remember": ["Sum of eigenvalues = trace."],
            },
            {
                "title": "Determinant and Product of Eigenvalues",
                "sections": [
                    {
                        "heading": "Relation",
                        "colour": "green",
                        "points": ["Determinant of A equals the product of its eigenvalues."],
                        "formula": "|A| = λ₁ × λ₂ × ... × λₙ",
                    },
                ],
                "remember": ["Product of eigenvalues = determinant."],
            },
            {
                "title": "Eigenvalues of A⁻¹, kA, Aᵐ",
                "sections": [
                    {
                        "heading": "Inverse and scalar multiple",
                        "colour": "blue",
                        "points": ["A⁻¹ has eigenvalues 1/λ₁, ..., 1/λₙ.", "kA (k ≠ 0) has eigenvalues kλ₁, ..., kλₙ."],
                        "formula": "",
                    },
                    {
                        "heading": "Power",
                        "colour": "orange",
                        "points": ["Aᵐ has eigenvalues λ₁ᵐ, ..., λₙᵐ."],
                        "formula": "",
                    },
                ],
                "remember": ["Same eigenvector, new eigenvalue."],
            },
            {
                "title": "Eigenvalues of adj(A) and A − kI",
                "sections": [
                    {
                        "heading": "Adjoint",
                        "colour": "blue",
                        "points": ["adj(A) has eigenvalues |A|/λ₁, ..., |A|/λₙ."],
                        "formula": "",
                    },
                    {
                        "heading": "Shift",
                        "colour": "green",
                        "points": ["A − kI has eigenvalues λ₁ − k, ..., λₙ − k."],
                        "formula": "",
                    },
                ],
                "remember": ["Shift by k: subtract k from each eigenvalue."],
            },
            {
                "title": "Spectrum and Spectral Matrix",
                "sections": [
                    {
                        "heading": "Spectrum",
                        "colour": "blue",
                        "points": ["The set of all eigenvalues of A."],
                        "formula": "",
                    },
                    {
                        "heading": "Spectral matrix",
                        "colour": "green",
                        "points": ["A diagonal matrix D whose diagonal entries are the eigenvalues of A."],
                        "formula": "",
                    },
                ],
                "remember": ["Spectrum = set of eigenvalues."],
            },
            {
                "title": "Transpose and Singularity",
                "sections": [
                    {
                        "heading": "Transpose",
                        "colour": "blue",
                        "points": ["A and Aᵀ have the same eigenvalues."],
                        "formula": "",
                    },
                    {
                        "heading": "Singularity",
                        "colour": "red",
                        "points": ["A is non-singular if and only if all eigenvalues are non-zero.", "A is singular if and only if at least one eigenvalue is 0."],
                        "formula": "|A| ≠ 0 ⇔ all λⱼ ≠ 0",
                    },
                ],
                "remember": ["Singular matrix has eigenvalue 0."],
            },
        ],
    },
    # ---------- Topic: Properties of Eigenvectors ----------
    {
        "name": "Properties of Eigenvectors",
        "colour": "green",
        "cards": [
            {
                "title": "Non-Uniqueness and Zero Rule",
                "sections": [
                    {
                        "heading": "Rules",
                        "colour": "blue",
                        "points": ["An eigenvector cannot be zero.", "It is not unique: if X is an eigenvector, kX is too (k ≠ 0).", "Distinct eigenvalues cannot share the same eigenvector."],
                        "formula": "",
                    },
                ],
                "remember": ["Eigenvectors are scalable, but never zero."],
            },
            {
                "title": "Linear Independence",
                "sections": [
                    {
                        "heading": "Distinct eigenvalues",
                        "colour": "green",
                        "points": ["Eigenvectors for distinct eigenvalues are linearly independent.", "An n × n matrix has at most n linearly independent eigenvectors."],
                        "formula": "",
                    },
                    {
                        "heading": "Repeated eigenvalues",
                        "colour": "orange",
                        "points": ["They may or may not give linearly independent eigenvectors."],
                        "formula": "",
                    },
                ],
                "remember": ["Distinct eigenvalues = independent eigenvectors."],
            },
            {
                "title": "Orthogonal Eigenvectors",
                "sections": [
                    {
                        "heading": "Condition",
                        "colour": "blue",
                        "points": ["Two eigenvectors X₁ and X₂ are orthogonal when their dot product is zero."],
                        "formula": "X₁ᵀ X₂ = 0",
                    },
                ],
                "remember": ["Orthogonal means X₁ᵀX₂ = 0."],
            },
            {
                "title": "Cramer's Rule for Homogeneous Equations",
                "sections": [
                    {
                        "heading": "System",
                        "colour": "blue",
                        "points": ["a₁x + b₁y + c₁z = 0 and a₂x + b₂y + c₂z = 0."],
                        "formula": "",
                    },
                    {
                        "heading": "Ratio",
                        "colour": "green",
                        "points": ["Ratio x : y : z from the 2 × 2 minors (note the minus sign on y)."],
                        "formula": "x / |b₁ c₁; b₂ c₂| = −y / |a₁ c₁; a₂ c₂| = z / |a₁ b₁; a₂ b₂|",
                    },
                ],
                "remember": ["The middle term carries a minus sign."],
            },
            {
                "title": "2 × 2 Characteristic Equation",
                "sections": [
                    {
                        "heading": "Shortcut",
                        "colour": "blue",
                        "points": ["S₁ is the trace a₁₁ + a₂₂.", "|A| = a₁₁a₂₂ − a₁₂a₂₁."],
                        "formula": "λ² − S₁λ + |A| = 0",
                    },
                ],
                "remember": ["2 × 2: λ² − (trace)λ + det = 0."],
            },
            {
                "title": "3 × 3 Characteristic Equation",
                "sections": [
                    {
                        "heading": "Shortcut",
                        "colour": "blue",
                        "points": ["S₁ = a₁₁ + a₂₂ + a₃₃ (trace).", "S₂ = M₁₁ + M₂₂ + M₃₃ (sum of principal diagonal 2nd-order minors).", "|A| is the determinant."],
                        "formula": "λ³ − S₁λ² + S₂λ − |A| = 0",
                    },
                ],
                "remember": ["3 × 3: S₁ = trace, S₂ = sum of diagonal minors."],
            },
        ],
    },
    # ---------- Topic: Symmetric Matrices and Method ----------
    {
        "name": "Symmetric Matrices and Method",
        "colour": "orange",
        "cards": [
            {
                "title": "Non-Symmetric vs Symmetric",
                "sections": [
                    {
                        "heading": "Non-symmetric",
                        "colour": "red",
                        "points": ["Eigenvalues can be real or complex.", "Repeated eigenvalues may give n or fewer independent eigenvectors (count is n − r, where r is the rank of the coefficient matrix)."],
                        "formula": "",
                    },
                    {
                        "heading": "Symmetric",
                        "colour": "green",
                        "points": ["Eigenvalues are always real.", "Eigenvectors are orthogonal, even for repeated eigenvalues."],
                        "formula": "",
                    },
                ],
                "remember": ["Symmetric matrix: real eigenvalues, orthogonal eigenvectors."],
            },
            {
                "title": "Steps to Find Eigenvalues and Eigenvectors (3 × 3)",
                "sections": [
                    {
                        "heading": "Eigenvalues",
                        "colour": "blue",
                        "points": ["Solve the cubic characteristic equation for λ₁, λ₂, λ₃."],
                        "formula": "λ³ − S₁λ² + S₂λ − |A| = 0",
                    },
                    {
                        "heading": "Eigenvectors",
                        "colour": "green",
                        "points": ["Set up (A − λI)X = 0.", "For distinct λᵢ, use Cramer's rule on two independent equations to get Xᵢ."],
                        "formula": "",
                    },
                ],
                "remember": ["Find λ first, then X for each λ."],
            },
            {
                "title": "Repeated Eigenvalues (Symmetric 3 × 3)",
                "sections": [
                    {
                        "heading": "Method",
                        "colour": "purple",
                        "points": ["Pick one linearly independent vector as X₁.", "Find X₂.", "Solve X₁ᵀX₃ = 0 and X₂ᵀX₃ = 0 for X₃ = [l m n]ᵀ."],
                        "formula": "",
                    },
                ],
                "remember": ["Repeated eigenvalue: build orthogonal vectors step by step."],
            },
        ],
    },
]
