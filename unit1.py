"""
LAUC - Unit 1: Matrices and Linear Algebra (flash-card content only)

Topics
  1. Rank of a Matrix
  2. System of Linear Equations (with electrical circuits)
  3. Linear Dependence and Independence
  4. Linear Transformation
  5. Eigenvalues and Eigenvectors

This file has no GUI code. The main app imports UNIT1_TOPICS from here.
Every card has a fixed id (u1-...), so saved progress is not lost if cards are re-ordered.
Formulas are LaTeX for Matplotlib MathText (no \\begin{matrix}); matrices are written
as plain text inside the bullet lines, e.g. [1 2 ; 3 4].
"""

BLUE = ("#3B82F6", "#EEF5FF")
GREEN = ("#22A55B", "#EEFAF2")
ORANGE = ("#F08C1A", "#FFF4E3")
PURPLE = ("#8B5CF6", "#F4EFFF")
RED = ("#E5484D", "#FFF0F0")


def section(heading, palette, lines=(), formula=None):
    return (heading, palette, list(lines), formula)


def card(card_id, title, sections, remember):
    return {"id": "u1-" + card_id, "title": title,
            "sections": sections, "remember": remember}


def topic(name, accent, cards):
    for item in cards:
        item["topic"] = name
    return {"name": name, "accent": accent, "cards": cards}


UNIT1_TOPICS = [
    # ------------------------------------------------------------------
    topic("Rank of a Matrix", "#8B5CF6", [
        card("rank-idea", "Rank: Basic Idea", [
            section("Definition", BLUE, [
                "Rank ρ(A) = number of linearly independent rows (or columns).",
                "Equivalent: the order of the largest square sub-matrix (minor) whose determinant is non-zero.",
            ]),
            section("Properties", GREEN, [
                "ρ(A) = ρ(Aᵀ)",
                "For an m × n matrix, ρ(A) ≤ min(m, n).",
                "The zero matrix has rank 0; every non-zero matrix has rank ≥ 1.",
            ], r"0\leq\rho(A)\leq\min(m,n)"),
        ], ["Row (or column) operations never change the rank.",
            "Rank tells how many rows carry genuinely new information."]),

        card("rank-echelon", "Finding Rank by Echelon Form", [
            section("Steps", BLUE, [
                "Use row operations (swap rows, multiply a row by k, Rᵢ → Rᵢ + kRⱼ) to reach upper-triangular (echelon) form.",
                "Count the non-zero rows. That count is the rank.",
            ]),
            section("Example", ORANGE, [
                "A = [1 2 3 ; 2 4 6 ; 1 0 1]",
                "R₂ → R₂ − 2R₁ gives [0 0 0].",
                "R₃ → R₃ − R₁ gives [0 −2 −2].",
                "Two non-zero rows remain.",
            ], r"\rho(A)\,=\,2"),
        ], ["A zero row after reduction means that row was dependent.",
            "For small matrices, confirm with minors."]),

        card("rank-normal", "Normal Form", [
            section("Idea", BLUE, [
                "Using row AND column operations, any matrix of rank r reduces to [ Iᵣ 0 ; 0 0 ].",
                "Iᵣ is the r × r identity matrix; zeros fill the rest.",
                "The number of 1s on the diagonal is the rank.",
            ]),
            section("Equivalent matrices", GREEN, [
                "If B is obtained from A by elementary operations, A and B are equivalent (A ~ B).",
                "Equivalent matrices have the same rank.",
            ], r"A\sim B\;\Rightarrow\;\rho(A)=\rho(B)"),
        ], ["Elementary operations: Rᵢ ↔ Rⱼ, Rᵢ → kRᵢ, Rᵢ → Rᵢ + kRⱼ.",
            "Column operations are fine for rank, but NOT when solving AX = B."]),

        card("rank-invertibility", "Rank and Invertibility", [
            section("Square matrix (n × n)", GREEN, [
                "ρ(A) = n ⇔ |A| ≠ 0 ⇔ A is non-singular (invertible).",
                "ρ(A) < n ⇔ |A| = 0 ⇔ A is singular.",
            ], r"\rho(A)=n\;\Leftrightarrow\;A^{-1}\;\mathrm{exists}"),
            section("Product rule", PURPLE, [
                "The rank of a product cannot exceed the rank of either factor.",
            ], r"\rho(AB)\leq\min\{\rho(A),\rho(B)\}"),
        ], ["Full rank = independent rows and independent columns.",
            "A singular matrix is rank deficient."]),
    ]),

    # ------------------------------------------------------------------
    topic("System of Linear Equations", "#22A55B", [
        card("sys-matrix-form", "Matrix Form AX = B", [
            section("Write the system", BLUE, [
                "m equations in n unknowns become one matrix equation.",
                "A = coefficient matrix, X = column of unknowns, B = column of constants.",
            ], r"AX\,=\,B"),
            section("Augmented matrix", GREEN, [
                "Attach B as an extra column next to A.",
                "Row operations on [A | B] solve the system.",
            ], r"[A\,|\,B]"),
            section("Example", ORANGE, [
                "x + y + z = 6",
                "2x − y + z = 3",
                "x + 2y − z = 2",
                "[A | B] = [1 1 1 | 6 ; 2 −1 1 | 3 ; 1 2 −1 | 2]",
            ]),
        ], ["Each row of [A | B] is one equation.",
            "Use ONLY row operations on [A | B]."]),

        card("sys-consistency", "Consistency: Rank Test", [
            section("Compare the ranks", BLUE, [
                "Reduce [A | B] to echelon form. Let n = number of unknowns.",
            ], r"r=\rho(A),\qquad r'=\rho([A\,|\,B])"),
            section("Decision rule", GREEN, [
                "r ≠ r′ → no solution (inconsistent).",
                "r = r′ = n → unique solution.",
                "r = r′ < n → infinitely many solutions (n − r free variables).",
            ]),
        ], ["Always check the ranks BEFORE solving.",
            "Free variables = n − r."]),

        card("sys-gauss", "Gauss Elimination: Worked Example", [
            section("Reduce [A | B]", BLUE, [
                "[A | B] = [1 1 1 | 6 ; 2 −1 1 | 3 ; 1 2 −1 | 2]",
                "R₂ → R₂ − 2R₁ gives [0 −3 −1 | −9].",
                "R₃ → R₃ − R₁ gives [0 1 −2 | −4].",
                "R₃ → 3R₃ + R₂ gives [0 0 −7 | −21].",
            ]),
            section("Ranks", GREEN, [
                "Three non-zero rows: r = r′ = 3 = n, so the solution is unique.",
            ]),
            section("Back-substitution", ORANGE, [
                "−7z = −21, so z = 3.",
                "−3y − z = −9, so y = 2.",
                "x + y + z = 6, so x = 1.",
            ], r"(x,y,z)\,=\,(1,2,3)"),
        ], ["Solve from the last equation upward.",
            "Check the answer in all the original equations."]),

        card("sys-cases", "Inconsistent and Infinite Cases", [
            section("No solution", RED, [
                "x + y = 2 and 2x + 2y = 5.",
                "R₂ → R₂ − 2R₁ gives [0 0 | 1], which says 0 = 1.",
            ], r"\rho(A)=1\neq\rho([A\,|\,B])=2"),
            section("Infinitely many solutions", GREEN, [
                "x + y = 2 and 2x + 2y = 4.",
                "R₂ becomes [0 0 | 0], so r = r′ = 1 < n = 2.",
                "One free variable: put y = t, then x = 2 − t.",
            ], r"n-r=2-1\,=\,1"),
        ], ["A row [0 0 … 0 | non-zero] means inconsistent.",
            "A row [0 0 … 0 | 0] only removes a repeated equation."]),

        card("sys-homogeneous", "Homogeneous System AX = 0", [
            section("Key fact", BLUE, [
                "Always consistent: X = 0 (the trivial solution) works.",
            ]),
            section("Non-trivial solutions", ORANGE, [
                "They exist only when ρ(A) < n.",
                "For a square A this means |A| = 0.",
            ], r"\rho(A)<n\;\Leftrightarrow\;\left|A\right|=0\;\;(\mathrm{square}\;A)"),
            section("Dependence link", GREEN, [
                "Columns of A are dependent ⇔ AX = 0 has a non-trivial solution.",
                "Number of independent solutions = n − ρ(A).",
            ]),
        ], ["|A| ≠ 0 → only the zero solution.",
            "More unknowns than equations → non-trivial solutions always exist."]),

        card("sys-mesh", "Circuits: Mesh-Current Method", [
            section("Laws used", BLUE, [
                "Ohm's law: voltage across a resistor = current × resistance.",
                "KVL: the sum of voltage drops around a closed loop equals the source voltage.",
                "KCL: current entering a node equals current leaving it.",
            ], r"V\,=\,IR"),
            section("Mesh model", ORANGE, [
                "Give each loop a clockwise current (I₁, I₂, …).",
                "Write one KVL equation per loop.",
                "A resistor shared by two loops carries the difference of the two loop currents.",
                "The result is a linear system in the loop currents.",
            ], r"[R]\,[I]\,=\,[V]"),
        ], ["n loops give n equations in n unknown currents.",
            "With all loops clockwise, R is symmetric (resistors only)."]),

        card("sys-circuit-example", "Circuit Example: Two Loops", [
            section("The circuit", BLUE, [
                "Loop 1: a 13 V source, a 3 Ω resistor and a shared 2 Ω resistor.",
                "Loop 2: the shared 2 Ω resistor and a 4 Ω resistor (no source).",
            ]),
            section("KVL equations", GREEN, [
                "Loop 1: (3 + 2) I₁ − 2 I₂ = 13",
                "Loop 2: −2 I₁ + (2 + 4) I₂ = 0",
                "R = [5 −2 ; −2 6],  V = [13 ; 0]",
            ], r"5I_1-2I_2=13,\qquad-2I_1+6I_2=0"),
            section("Solve", ORANGE, [
                "|R| = 5 × 6 − (−2)(−2) = 26 ≠ 0, so ρ(R) = 2 and the solution is unique.",
                "From loop 2: I₁ = 3 I₂. Put in loop 1: 13 I₂ = 13.",
            ], r"I_1=3\,\mathrm{A},\qquad I_2=1\,\mathrm{A}"),
        ], ["Unique solution ⇔ ρ(R) = number of loops ⇔ |R| ≠ 0.",
            "Check: 5(3) − 2(1) = 13 and −2(3) + 6(1) = 0."]),
    ]),

    # ------------------------------------------------------------------
    topic("Linear Dependence and Independence", "#F08C1A", [
        card("dep-definition", "Dependent and Independent Vectors", [
            section("Linear combination", BLUE, [
                "A linear combination of X₁, …, Xₙ uses scalars c₁, …, cₙ.",
            ], r"c_1X_1+c_2X_2+\cdots+c_nX_n"),
            section("Dependent", RED, [
                "The combination equals 0 for scalars that are NOT all zero.",
                "Then at least one vector can be written using the others.",
            ], r"c_1X_1+\cdots+c_nX_n=0,\quad\mathrm{some}\;c_i\neq0"),
            section("Independent", GREEN, [
                "The combination equals 0 ONLY when every scalar is zero.",
            ], r"c_1X_1+\cdots+c_nX_n=0\;\Rightarrow\;c_1=\cdots=c_n=0"),
        ], ["Dependent = some vector is redundant.",
            "Independent = every vector adds a new direction."]),

        card("dep-rank-test", "Test Using Rank", [
            section("Method", BLUE, [
                "Write the n vectors as the rows of a matrix A.",
                "Find ρ(A) by row reduction and compare it with n (the number of vectors).",
            ], r"\rho(A)=n\Rightarrow\mathrm{independent},\qquad\rho(A)<n\Rightarrow\mathrm{dependent}"),
            section("Square case", GREEN, [
                "For n vectors with n components each, the determinant is quicker.",
            ], r"\left|A\right|\neq0\Rightarrow\mathrm{independent},\qquad\left|A\right|=0\Rightarrow\mathrm{dependent}"),
        ], ["n = number of VECTORS, not the number of components.",
            "Using rows or columns gives the same rank."]),

        card("dep-examples", "Worked Examples", [
            section("Dependent set", RED, [
                "X₁ = (1, 2, 3),  X₂ = (2, 4, 6),  X₃ = (1, 0, 1)",
                "The matrix has two non-zero rows after reduction, so ρ = 2 < 3.",
                "X₂ = 2X₁, which gives the relation below.",
            ], r"2X_1-X_2+0\cdot X_3=0"),
            section("Independent set", GREEN, [
                "X₁ = (1, 1, 0),  X₂ = (0, 1, 1),  X₃ = (1, 0, 1)",
                "|A| = 2 ≠ 0, so ρ = 3 = n.",
            ], r"\left|A\right|=2\neq0"),
        ], ["A dependent set gives a relation you can write down.",
            "Always state the rank and compare it with n."]),

        card("dep-facts", "Useful Facts", [
            section("Quick checks", BLUE, [
                "Any set containing the zero vector is dependent.",
                "Two vectors are dependent ⇔ one is a scalar multiple of the other.",
                "More than n vectors in an n-dimensional space are always dependent.",
            ], r"m>n\;\Rightarrow\;\mathrm{dependent}"),
            section("Subsets", GREEN, [
                "Any subset of an independent set is independent.",
                "Adding vectors to a dependent set keeps it dependent.",
            ]),
        ], ["In Rⁿ there can be at most n independent vectors.",
            "The largest independent set has size equal to the rank."]),
    ]),

    # ------------------------------------------------------------------
    topic("Linear Transformation", "#E5484D", [
        card("lt-definition", "Linear Transformation: Definition", [
            section("Definition", BLUE, [
                "T: V → W is linear if it respects addition and scalar multiplication.",
            ], r"T(u+v)=T(u)+T(v),\qquad T(cu)=cT(u)"),
            section("One combined test", GREEN, [
                "Both rules can be checked together.",
            ], r"T(au+bv)\,=\,aT(u)+bT(v)"),
            section("Quick rejection test", RED, [
                "A linear T must send 0 to 0. If not, T is not linear.",
                "Example: T(x, y) = (x + 1, y) is NOT linear because T(0, 0) = (1, 0).",
            ], r"T(0)\,=\,0"),
        ], ["Linear means no added constants and no squares or products of variables.",
            "T(0) = 0 is necessary but not sufficient."]),

        card("lt-matrix", "Matrix of a Linear Transformation", [
            section("Matrix form", BLUE, [
                "Every linear T: Rⁿ → Rᵐ can be written as T(X) = AX with A of size m × n.",
            ], r"T(X)\,=\,AX"),
            section("How to build A", GREEN, [
                "Find T of each standard basis vector e₁, …, eₙ.",
                "Place those images as the COLUMNS of A.",
            ], r"A=\left[T(e_1)\;\;T(e_2)\;\cdots\;T(e_n)\right]"),
            section("Example", ORANGE, [
                "T(e₁) = T(1, 0) = (2, 1) and T(e₂) = T(0, 1) = (1, −3).",
                "So A = [2 1 ; 1 −3].",
            ], r"T(x,y)=(2x+y,\;x-3y)"),
        ], ["Columns of A = images of the basis vectors.",
            "Size of A = (output dimension) × (input dimension)."]),

        card("lt-geometric", "Standard Transformations of the Plane", [
            section("Rotation by θ (anticlockwise)", BLUE, [
                "A = [cos θ  −sin θ ; sin θ  cos θ]",
            ], r"x'=x\cos\theta-y\sin\theta,\qquad y'=x\sin\theta+y\cos\theta"),
            section("Reflections", GREEN, [
                "In the x-axis: (x, y) → (x, −y),  A = [1 0 ; 0 −1].",
                "In the y-axis: (x, y) → (−x, y),  A = [−1 0 ; 0 1].",
                "In the line y = x: (x, y) → (y, x),  A = [0 1 ; 1 0].",
            ]),
            section("Scaling and projection", ORANGE, [
                "Scaling by k: (x, y) → (kx, ky),  A = k·I.",
                "Projection on the x-axis: (x, y) → (x, 0),  A = [1 0 ; 0 0].",
            ]),
        ], ["Rotation has |A| = 1; reflection has |A| = −1.",
            "A projection is NOT invertible because |A| = 0."]),

        card("lt-kernel", "Kernel, Range and Rank–Nullity", [
            section("Kernel (null space)", BLUE, [
                "All vectors that T sends to zero.",
            ], r"\ker T=\{X:\;AX=0\}"),
            section("Range (image)", GREEN, [
                "All possible outputs AX. Its dimension equals the rank of A.",
            ], r"\dim(\mathrm{Range}\,T)=\rho(A)"),
            section("Rank–nullity theorem", ORANGE, [
                "For T: Rⁿ → Rᵐ, the input dimension splits into rank plus nullity.",
            ], r"n=\mathrm{rank}+\mathrm{nullity},\qquad\mathrm{nullity}=n-\rho(A)"),
            section("Example", PURPLE, [
                "A = [1 2 3 ; 2 4 6 ; 1 0 1] has ρ = 2 and n = 3, so nullity = 1.",
                "Solving AX = 0 gives a kernel spanned by (1, 1, −1).",
            ]),
        ], ["T is one-to-one ⇔ kernel = {0} ⇔ nullity = 0.",
            "For square A: T is invertible ⇔ |A| ≠ 0."]),

        card("lt-composition", "Composition and Inverse", [
            section("Composition", BLUE, [
                "Doing T₁ first and then T₂ has the matrix A₂A₁ (order reversed).",
            ], r"(T_2\circ T_1)(X)=A_2A_1X"),
            section("Inverse", GREEN, [
                "T is invertible exactly when A is non-singular; T⁻¹ has matrix A⁻¹.",
            ], r"T^{-1}(X)=A^{-1}X,\qquad\left|A\right|\neq0"),
        ], ["Order matters: A₂A₁ is usually different from A₁A₂.",
            "The matrix nearest X acts first."]),
    ]),

    # ------------------------------------------------------------------
    topic("Eigenvalues and Eigenvectors", "#14B8A6", [
        card("eig-idea", "Eigenvalue: Basic Idea", [
            section("Definition", BLUE, [
                "A non-zero vector X whose direction is unchanged by A is an eigenvector.",
                "The stretch factor λ is its eigenvalue.",
            ], r"AX=\lambda X,\qquad X\neq0"),
            section("Characteristic equation", ORANGE, [
                "Rewrite as (A − λI)X = 0. A non-trivial X needs (A − λI) to be singular.",
            ], r"\left|A-\lambda I\right|=0"),
        ], ["An n × n matrix has n eigenvalues (counting repeats).",
            "λ can be zero or complex; X can never be the zero vector."]),

        card("eig-char-eq", "Writing the Characteristic Equation", [
            section("2 × 2 shortcut", BLUE, [
                "Use the trace (sum of diagonal entries) and the determinant.",
            ], r"\lambda^2-(\mathrm{trace}\,A)\lambda+\left|A\right|=0"),
            section("Example", GREEN, [
                "A = [2 1 ; 1 2]: trace = 4 and |A| = 3.",
                "λ² − 4λ + 3 = 0, so (λ − 1)(λ − 3) = 0.",
            ], r"\lambda=1,\;3"),
            section("3 × 3 matrix", ORANGE, [
                "S₁ = trace,  S₂ = sum of the principal 2 × 2 minors,  S₃ = |A|.",
            ], r"\lambda^3-S_1\lambda^2+S_2\lambda-S_3=0"),
        ], ["Signs alternate: +, −, +, − in the 3 × 3 case.",
            "Check: the roots must add up to the trace."]),

        card("eig-vectors", "Finding Eigenvectors", [
            section("Steps", GREEN, [
                "1. Solve |A − λI| = 0 to get each λ.",
                "2. For each λ, solve (A − λI)X = 0.",
                "3. Any non-zero multiple of X is also an eigenvector.",
            ]),
            section("Example", PURPLE, [
                "A = [2 1 ; 1 2] with λ = 1 and λ = 3.",
                "λ = 1: (A − I)X = 0 gives x + y = 0, so X₁ = (1, −1).",
                "λ = 3: (A − 3I)X = 0 gives −x + y = 0, so X₂ = (1, 1).",
            ], r"X_1=(1,-1),\qquad X_2=(1,1)"),
        ], ["Eigenvectors of distinct eigenvalues are linearly independent.",
            "Each λ gives a whole line of vectors (its eigenspace)."]),

        card("eig-properties", "Properties of Eigenvalues", [
            section("Sum and product", BLUE, [
                "Sum of eigenvalues = trace of A.",
                "Product of eigenvalues = |A|.",
            ], r"\sum\lambda_i=\mathrm{trace}(A),\qquad\prod\lambda_i=\left|A\right|"),
            section("Other results", GREEN, [
                "A and Aᵀ have the same eigenvalues.",
                "Aᵏ has eigenvalues λᵏ; A⁻¹ has eigenvalues 1/λ; A + kI has λ + k.",
                "A is singular ⇔ 0 is an eigenvalue.",
                "A triangular or diagonal matrix has its diagonal entries as eigenvalues.",
                "A real symmetric matrix has real eigenvalues.",
            ]),
        ], ["Quick check: trace and determinant must match the eigenvalues.",
            "A⁻¹ exists only if no eigenvalue is zero."]),

        card("eig-cayley", "Cayley–Hamilton Theorem", [
            section("Statement", BLUE, [
                "Every square matrix satisfies its own characteristic equation.",
            ], r"p(\lambda)=\left|A-\lambda I\right|\;\Rightarrow\;p(A)=0"),
            section("Example", ORANGE, [
                "A = [2 1 ; 1 2] has λ² − 4λ + 3 = 0.",
                "Replace λ by A and the constant 3 by 3I.",
            ], r"A^2-4A+3I\,=\,0"),
            section("Finding the inverse", GREEN, [
                "Rearrange: 3I = 4A − A², then multiply by A⁻¹ and divide by 3.",
            ], r"A^{-1}=\frac{1}{3}(4I-A)"),
        ], ["The constant term becomes a constant times I.",
            "Use it for A⁻¹ and for higher powers of A."]),

        card("eig-diagonalization", "Diagonalization and Powers of A", [
            section("Idea", BLUE, [
                "If A has n linearly independent eigenvectors, put them as the columns of P.",
                "Then P⁻¹AP is the diagonal matrix D of eigenvalues.",
            ], r"P^{-1}AP\,=\,D"),
            section("Powers", GREEN, [
                "Raising a diagonal matrix to a power is easy: just power each diagonal entry.",
            ], r"A^n\,=\,PD^nP^{-1}"),
            section("Example", ORANGE, [
                "A = [2 1 ; 1 2], P = [1 1 ; −1 1] (columns X₁, X₂), D = diag(1, 3).",
            ], r"D^n=\mathrm{diag}(1,\,3^n)"),
        ], ["Needs n independent eigenvectors; n distinct eigenvalues guarantee it.",
            "A real symmetric matrix is always diagonalizable."]),
    ]),
]
