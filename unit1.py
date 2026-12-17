# unit1.py: only the Unit 1 study content. main.py reads it and draws the screens.
#
# How it is arranged (same layout as unit2.py, unit3.py and unit4.py):
#   TITLE  = name of the unit
#   TOPICS = list of topics; each topic has a name, a colour and a list of cards
#   card   = title, sections (numbered boxes) and "remember" points
#   section = heading, colour, points (bullet lines) and formula ("" means none)
# Colours you can use: blue, green, orange, purple, red, yellow
#
# Formulas are written in LaTeX (raw strings) and drawn by main.py with Matplotlib MathText.
# Matplotlib cannot draw \begin{matrix}, so matrices are written as text in the bullet
# lines, for example [1 2 ; 3 4], where ";" starts a new row.

TITLE = "Unit 1: Matrices-I"

TOPICS = [
    # ---------- Topic: Rank of a Matrix ----------
    {
        "name": "Rank of a Matrix",
        "colour": "purple",
        "cards": [
            {
                "title": "Rank: Basic Idea",
                "sections": [
                    {
                        "heading": "Definition",
                        "colour": "blue",
                        "points": ["Rank ρ(A) = number of linearly independent rows (or columns).", "Equivalent: the order of the largest square sub-matrix (minor) whose determinant is non-zero."],
                        "formula": "",
                    },
                    {
                        "heading": "Properties",
                        "colour": "green",
                        "points": ["ρ(A) = ρ(Aᵀ)", "For an m × n matrix, ρ(A) ≤ min(m, n).", "The zero matrix has rank 0; every non-zero matrix has rank ≥ 1."],
                        "formula": r"0\leq\rho(A)\leq\min(m,n)",
                    },
                ],
                "remember": ["Row (or column) operations never change the rank.", "Rank tells how many rows carry genuinely new information."],
            },
            {
                "title": "Finding Rank by Echelon Form",
                "sections": [
                    {
                        "heading": "Steps",
                        "colour": "blue",
                        "points": ["Use row operations (swap rows, multiply a row by k, Rᵢ → Rᵢ + kRⱼ) to reach upper-triangular (echelon) form.", "Count the non-zero rows. That count is the rank."],
                        "formula": "",
                    },
                    {
                        "heading": "Example",
                        "colour": "orange",
                        "points": ["A = [1 2 3 ; 2 4 6 ; 1 0 1]", "R₂ → R₂ − 2R₁ gives [0 0 0].", "R₃ → R₃ − R₁ gives [0 −2 −2].", "Two non-zero rows remain."],
                        "formula": r"\rho(A)\,=\,2",
                    },
                ],
                "remember": ["A zero row after reduction means that row was dependent.", "For small matrices, confirm with minors."],
            },
            {
                "title": "Normal Form",
                "sections": [
                    {
                        "heading": "Idea",
                        "colour": "blue",
                        "points": ["Using row AND column operations, any matrix of rank r reduces to [ Iᵣ 0 ; 0 0 ].", "Iᵣ is the r × r identity matrix; zeros fill the rest.", "The number of 1s on the diagonal is the rank."],
                        "formula": "",
                    },
                    {
                        "heading": "Equivalent matrices",
                        "colour": "green",
                        "points": ["If B is obtained from A by elementary operations, A and B are equivalent (A ~ B).", "Equivalent matrices have the same rank."],
                        "formula": r"A\sim B\;\Rightarrow\;\rho(A)=\rho(B)",
                    },
                ],
                "remember": ["Elementary operations: Rᵢ ↔ Rⱼ, Rᵢ → kRᵢ, Rᵢ → Rᵢ + kRⱼ.", "Column operations are fine for rank, but NOT when solving AX = B."],
            },
            {
                "title": "Rank and Invertibility",
                "sections": [
                    {
                        "heading": "Square matrix (n × n)",
                        "colour": "green",
                        "points": ["ρ(A) = n ⇔ |A| ≠ 0 ⇔ A is non-singular (invertible).", "ρ(A) < n ⇔ |A| = 0 ⇔ A is singular."],
                        "formula": r"\rho(A)=n\;\Leftrightarrow\;A^{-1}\;\mathrm{exists}",
                    },
                    {
                        "heading": "Product rule",
                        "colour": "purple",
                        "points": ["The rank of a product cannot exceed the rank of either factor."],
                        "formula": r"\rho(AB)\leq\min\{\rho(A),\rho(B)\}",
                    },
                ],
                "remember": ["Full rank = independent rows and independent columns.", "A singular matrix is rank deficient."],
            },
        ],
    },
    # ---------- Topic: System of Linear Equations ----------
    {
        "name": "System of Linear Equations",
        "colour": "green",
        "cards": [
            {
                "title": "Matrix Form AX = B",
                "sections": [
                    {
                        "heading": "Write the system",
                        "colour": "blue",
                        "points": ["m equations in n unknowns become one matrix equation.", "A = coefficient matrix, X = column of unknowns, B = column of constants."],
                        "formula": r"AX\,=\,B",
                    },
                    {
                        "heading": "Augmented matrix",
                        "colour": "green",
                        "points": ["Attach B as an extra column next to A.", "Row operations on [A | B] solve the system."],
                        "formula": r"[A\,|\,B]",
                    },
                    {
                        "heading": "Example",
                        "colour": "orange",
                        "points": ["x + y + z = 6", "2x − y + z = 3", "x + 2y − z = 2", "[A | B] = [1 1 1 | 6 ; 2 −1 1 | 3 ; 1 2 −1 | 2]"],
                        "formula": "",
                    },
                ],
                "remember": ["Each row of [A | B] is one equation.", "Use ONLY row operations on [A | B]."],
            },
            {
                "title": "Consistency: Rank Test",
                "sections": [
                    {
                        "heading": "Compare the ranks",
                        "colour": "blue",
                        "points": ["Reduce [A | B] to echelon form. Let n = number of unknowns."],
                        "formula": r"r=\rho(A),\qquad r'=\rho([A\,|\,B])",
                    },
                    {
                        "heading": "Decision rule",
                        "colour": "green",
                        "points": ["r ≠ r′ → no solution (inconsistent).", "r = r′ = n → unique solution.", "r = r′ < n → infinitely many solutions (n − r free variables)."],
                        "formula": "",
                    },
                ],
                "remember": ["Always check the ranks BEFORE solving.", "Free variables = n − r."],
            },
            {
                "title": "Gauss Elimination: Worked Example",
                "sections": [
                    {
                        "heading": "Reduce [A | B]",
                        "colour": "blue",
                        "points": ["[A | B] = [1 1 1 | 6 ; 2 −1 1 | 3 ; 1 2 −1 | 2]", "R₂ → R₂ − 2R₁ gives [0 −3 −1 | −9].", "R₃ → R₃ − R₁ gives [0 1 −2 | −4].", "R₃ → 3R₃ + R₂ gives [0 0 −7 | −21]."],
                        "formula": "",
                    },
                    {
                        "heading": "Ranks",
                        "colour": "green",
                        "points": ["Three non-zero rows: r = r′ = 3 = n, so the solution is unique."],
                        "formula": "",
                    },
                    {
                        "heading": "Back-substitution",
                        "colour": "orange",
                        "points": ["−7z = −21, so z = 3.", "−3y − z = −9, so y = 2.", "x + y + z = 6, so x = 1."],
                        "formula": r"(x,y,z)\,=\,(1,2,3)",
                    },
                ],
                "remember": ["Solve from the last equation upward.", "Check the answer in all the original equations."],
            },
            {
                "title": "Inconsistent and Infinite Cases",
                "sections": [
                    {
                        "heading": "No solution",
                        "colour": "red",
                        "points": ["x + y = 2 and 2x + 2y = 5.", "R₂ → R₂ − 2R₁ gives [0 0 | 1], which says 0 = 1."],
                        "formula": r"\rho(A)=1\neq\rho([A\,|\,B])=2",
                    },
                    {
                        "heading": "Infinitely many solutions",
                        "colour": "green",
                        "points": ["x + y = 2 and 2x + 2y = 4.", "R₂ becomes [0 0 | 0], so r = r′ = 1 < n = 2.", "One free variable: put y = t, then x = 2 − t."],
                        "formula": r"n-r=2-1\,=\,1",
                    },
                ],
                "remember": ["A row [0 0 … 0 | non-zero] means inconsistent.", "A row [0 0 … 0 | 0] only removes a repeated equation."],
            },
            {
                "title": "Homogeneous System AX = 0",
                "sections": [
                    {
                        "heading": "Key fact",
                        "colour": "blue",
                        "points": ["Always consistent: X = 0 (the trivial solution) works."],
                        "formula": "",
                    },
                    {
                        "heading": "Non-trivial solutions",
                        "colour": "orange",
                        "points": ["They exist only when ρ(A) < n.", "For a square A this means |A| = 0."],
                        "formula": r"\rho(A)<n\;\Leftrightarrow\;\left|A\right|=0\;\;(\mathrm{square}\;A)",
                    },
                    {
                        "heading": "Dependence link",
                        "colour": "green",
                        "points": ["Columns of A are dependent ⇔ AX = 0 has a non-trivial solution.", "Number of independent solutions = n − ρ(A)."],
                        "formula": "",
                    },
                ],
                "remember": ["|A| ≠ 0 → only the zero solution.", "More unknowns than equations → non-trivial solutions always exist."],
            },
            {
                "title": "Circuits: Mesh-Current Method",
                "sections": [
                    {
                        "heading": "Laws used",
                        "colour": "blue",
                        "points": ["Ohm's law: voltage across a resistor = current × resistance.", "KVL: the sum of voltage drops around a closed loop equals the source voltage.", "KCL: current entering a node equals current leaving it."],
                        "formula": r"V\,=\,IR",
                    },
                    {
                        "heading": "Mesh model",
                        "colour": "orange",
                        "points": ["Give each loop a clockwise current (I₁, I₂, …).", "Write one KVL equation per loop.", "A resistor shared by two loops carries the difference of the two loop currents.", "The result is a linear system in the loop currents."],
                        "formula": r"[R]\,[I]\,=\,[V]",
                    },
                ],
                "remember": ["n loops give n equations in n unknown currents.", "With all loops clockwise, R is symmetric (resistors only)."],
            },
            {
                "title": "Circuit Example: Two Loops",
                "sections": [
                    {
                        "heading": "The circuit",
                        "colour": "blue",
                        "points": ["Loop 1: a 13 V source, a 3 Ω resistor and a shared 2 Ω resistor.", "Loop 2: the shared 2 Ω resistor and a 4 Ω resistor (no source)."],
                        "formula": "",
                    },
                    {
                        "heading": "KVL equations",
                        "colour": "green",
                        "points": ["Loop 1: (3 + 2) I₁ − 2 I₂ = 13", "Loop 2: −2 I₁ + (2 + 4) I₂ = 0", "R = [5 −2 ; −2 6],  V = [13 ; 0]"],
                        "formula": r"5I_1-2I_2=13,\qquad-2I_1+6I_2=0",
                    },
                    {
                        "heading": "Solve",
                        "colour": "orange",
                        "points": ["|R| = 5 × 6 − (−2)(−2) = 26 ≠ 0, so ρ(R) = 2 and the solution is unique.", "From loop 2: I₁ = 3 I₂. Put in loop 1: 13 I₂ = 13."],
                        "formula": r"I_1=3\,\mathrm{A},\qquad I_2=1\,\mathrm{A}",
                    },
                ],
                "remember": ["Unique solution ⇔ ρ(R) = number of loops ⇔ |R| ≠ 0.", "Check: 5(3) − 2(1) = 13 and −2(3) + 6(1) = 0."],
            },
        ],
    },
    # ---------- Topic: Linear Dependence and Independence ----------
    {
        "name": "Linear Dependence and Independence",
        "colour": "orange",
        "cards": [
            {
                "title": "Dependent and Independent Vectors",
                "sections": [
                    {
                        "heading": "Linear combination",
                        "colour": "blue",
                        "points": ["A linear combination of X₁, …, Xₙ uses scalars c₁, …, cₙ."],
                        "formula": r"c_1X_1+c_2X_2+\cdots+c_nX_n",
                    },
                    {
                        "heading": "Dependent",
                        "colour": "red",
                        "points": ["The combination equals 0 for scalars that are NOT all zero.", "Then at least one vector can be written using the others."],
                        "formula": r"c_1X_1+\cdots+c_nX_n=0,\quad\mathrm{some}\;c_i\neq0",
                    },
                    {
                        "heading": "Independent",
                        "colour": "green",
                        "points": ["The combination equals 0 ONLY when every scalar is zero."],
                        "formula": r"c_1X_1+\cdots+c_nX_n=0\;\Rightarrow\;c_1=\cdots=c_n=0",
                    },
                ],
                "remember": ["Dependent = some vector is redundant.", "Independent = every vector adds a new direction."],
            },
            {
                "title": "Test Using Rank",
                "sections": [
                    {
                        "heading": "Method",
                        "colour": "blue",
                        "points": ["Write the n vectors as the rows of a matrix A.", "Find ρ(A) by row reduction and compare it with n (the number of vectors)."],
                        "formula": r"\rho(A)=n\Rightarrow\mathrm{independent},\qquad\rho(A)<n\Rightarrow\mathrm{dependent}",
                    },
                    {
                        "heading": "Square case",
                        "colour": "green",
                        "points": ["For n vectors with n components each, the determinant is quicker."],
                        "formula": r"\left|A\right|\neq0\Rightarrow\mathrm{independent},\qquad\left|A\right|=0\Rightarrow\mathrm{dependent}",
                    },
                ],
                "remember": ["n = number of VECTORS, not the number of components.", "Using rows or columns gives the same rank."],
            },
            {
                "title": "Worked Examples",
                "sections": [
                    {
                        "heading": "Dependent set",
                        "colour": "red",
                        "points": ["X₁ = (1, 2, 3),  X₂ = (2, 4, 6),  X₃ = (1, 0, 1)", "The matrix has two non-zero rows after reduction, so ρ = 2 < 3.", "X₂ = 2X₁, which gives the relation below."],
                        "formula": r"2X_1-X_2+0\cdot X_3=0",
                    },
                    {
                        "heading": "Independent set",
                        "colour": "green",
                        "points": ["X₁ = (1, 1, 0),  X₂ = (0, 1, 1),  X₃ = (1, 0, 1)", "|A| = 2 ≠ 0, so ρ = 3 = n."],
                        "formula": r"\left|A\right|=2\neq0",
                    },
                ],
                "remember": ["A dependent set gives a relation you can write down.", "Always state the rank and compare it with n."],
            },
            {
                "title": "Useful Facts",
                "sections": [
                    {
                        "heading": "Quick checks",
                        "colour": "blue",
                        "points": ["Any set containing the zero vector is dependent.", "Two vectors are dependent ⇔ one is a scalar multiple of the other.", "More than n vectors in an n-dimensional space are always dependent."],
                        "formula": r"m>n\;\Rightarrow\;\mathrm{dependent}",
                    },
                    {
                        "heading": "Subsets",
                        "colour": "green",
                        "points": ["Any subset of an independent set is independent.", "Adding vectors to a dependent set keeps it dependent."],
                        "formula": "",
                    },
                ],
                "remember": ["In Rⁿ there can be at most n independent vectors.", "The largest independent set has size equal to the rank."],
            },
        ],
    },
    # ---------- Topic: Linear Transformation ----------
    {
        "name": "Linear Transformation",
        "colour": "red",
        "cards": [
            {
                "title": "Linear Transformation: Definition",
                "sections": [
                    {
                        "heading": "Definition",
                        "colour": "blue",
                        "points": ["T: V → W is linear if it respects addition and scalar multiplication."],
                        "formula": r"T(u+v)=T(u)+T(v),\qquad T(cu)=cT(u)",
                    },
                    {
                        "heading": "One combined test",
                        "colour": "green",
                        "points": ["Both rules can be checked together."],
                        "formula": r"T(au+bv)\,=\,aT(u)+bT(v)",
                    },
                    {
                        "heading": "Quick rejection test",
                        "colour": "red",
                        "points": ["A linear T must send 0 to 0. If not, T is not linear.", "Example: T(x, y) = (x + 1, y) is NOT linear because T(0, 0) = (1, 0)."],
                        "formula": r"T(0)\,=\,0",
                    },
                ],
                "remember": ["Linear means no added constants and no squares or products of variables.", "T(0) = 0 is necessary but not sufficient."],
            },
            {
                "title": "Matrix of a Linear Transformation",
                "sections": [
                    {
                        "heading": "Matrix form",
                        "colour": "blue",
                        "points": ["Every linear T: Rⁿ → Rᵐ can be written as T(X) = AX with A of size m × n."],
                        "formula": r"T(X)\,=\,AX",
                    },
                    {
                        "heading": "How to build A",
                        "colour": "green",
                        "points": ["Find T of each standard basis vector e₁, …, eₙ.", "Place those images as the COLUMNS of A."],
                        "formula": r"A=\left[T(e_1)\;\;T(e_2)\;\cdots\;T(e_n)\right]",
                    },
                    {
                        "heading": "Example",
                        "colour": "orange",
                        "points": ["T(e₁) = T(1, 0) = (2, 1) and T(e₂) = T(0, 1) = (1, −3).", "So A = [2 1 ; 1 −3]."],
                        "formula": r"T(x,y)=(2x+y,\;x-3y)",
                    },
                ],
                "remember": ["Columns of A = images of the basis vectors.", "Size of A = (output dimension) × (input dimension)."],
            },
            {
                "title": "Standard Transformations of the Plane",
                "sections": [
                    {
                        "heading": "Rotation by θ (anticlockwise)",
                        "colour": "blue",
                        "points": ["A = [cos θ  −sin θ ; sin θ  cos θ]"],
                        "formula": r"x'=x\cos\theta-y\sin\theta,\qquad y'=x\sin\theta+y\cos\theta",
                    },
                    {
                        "heading": "Reflections",
                        "colour": "green",
                        "points": ["In the x-axis: (x, y) → (x, −y),  A = [1 0 ; 0 −1].", "In the y-axis: (x, y) → (−x, y),  A = [−1 0 ; 0 1].", "In the line y = x: (x, y) → (y, x),  A = [0 1 ; 1 0]."],
                        "formula": "",
                    },
                    {
                        "heading": "Scaling and projection",
                        "colour": "orange",
                        "points": ["Scaling by k: (x, y) → (kx, ky),  A = k·I.", "Projection on the x-axis: (x, y) → (x, 0),  A = [1 0 ; 0 0]."],
                        "formula": "",
                    },
                ],
                "remember": ["Rotation has |A| = 1; reflection has |A| = −1.", "A projection is NOT invertible because |A| = 0."],
            },
            {
                "title": "Kernel, Range and Rank–Nullity",
                "sections": [
                    {
                        "heading": "Kernel (null space)",
                        "colour": "blue",
                        "points": ["All vectors that T sends to zero."],
                        "formula": r"\ker T=\{X:\;AX=0\}",
                    },
                    {
                        "heading": "Range (image)",
                        "colour": "green",
                        "points": ["All possible outputs AX. Its dimension equals the rank of A."],
                        "formula": r"\dim(\mathrm{Range}\,T)=\rho(A)",
                    },
                    {
                        "heading": "Rank–nullity theorem",
                        "colour": "orange",
                        "points": ["For T: Rⁿ → Rᵐ, the input dimension splits into rank plus nullity."],
                        "formula": r"n=\mathrm{rank}+\mathrm{nullity},\qquad\mathrm{nullity}=n-\rho(A)",
                    },
                    {
                        "heading": "Example",
                        "colour": "purple",
                        "points": ["A = [1 2 3 ; 2 4 6 ; 1 0 1] has ρ = 2 and n = 3, so nullity = 1.", "Solving AX = 0 gives a kernel spanned by (1, 1, −1)."],
                        "formula": "",
                    },
                ],
                "remember": ["T is one-to-one ⇔ kernel = {0} ⇔ nullity = 0.", "For square A: T is invertible ⇔ |A| ≠ 0."],
            },
            {
                "title": "Composition and Inverse",
                "sections": [
                    {
                        "heading": "Composition",
                        "colour": "blue",
                        "points": ["Doing T₁ first and then T₂ has the matrix A₂A₁ (order reversed)."],
                        "formula": r"(T_2\circ T_1)(X)=A_2A_1X",
                    },
                    {
                        "heading": "Inverse",
                        "colour": "green",
                        "points": ["T is invertible exactly when A is non-singular; T⁻¹ has matrix A⁻¹."],
                        "formula": r"T^{-1}(X)=A^{-1}X,\qquad\left|A\right|\neq0",
                    },
                ],
                "remember": ["Order matters: A₂A₁ is usually different from A₁A₂.", "The matrix nearest X acts first."],
            },
        ],
    },
    # ---------- Topic: Eigenvalues and Eigenvectors ----------
    {
        "name": "Eigenvalues and Eigenvectors",
        "colour": "blue",
        "cards": [
            {
                "title": "Eigenvalue: Basic Idea",
                "sections": [
                    {
                        "heading": "Definition",
                        "colour": "blue",
                        "points": ["A non-zero vector X whose direction is unchanged by A is an eigenvector.", "The stretch factor λ is its eigenvalue."],
                        "formula": r"AX=\lambda X,\qquad X\neq0",
                    },
                    {
                        "heading": "Characteristic equation",
                        "colour": "orange",
                        "points": ["Rewrite as (A − λI)X = 0. A non-trivial X needs (A − λI) to be singular."],
                        "formula": r"\left|A-\lambda I\right|=0",
                    },
                ],
                "remember": ["An n × n matrix has n eigenvalues (counting repeats).", "λ can be zero or complex; X can never be the zero vector."],
            },
            {
                "title": "Writing the Characteristic Equation",
                "sections": [
                    {
                        "heading": "2 × 2 shortcut",
                        "colour": "blue",
                        "points": ["Use the trace (sum of diagonal entries) and the determinant."],
                        "formula": r"\lambda^2-(\mathrm{trace}\,A)\lambda+\left|A\right|=0",
                    },
                    {
                        "heading": "Example",
                        "colour": "green",
                        "points": ["A = [2 1 ; 1 2]: trace = 4 and |A| = 3.", "λ² − 4λ + 3 = 0, so (λ − 1)(λ − 3) = 0."],
                        "formula": r"\lambda=1,\;3",
                    },
                    {
                        "heading": "3 × 3 matrix",
                        "colour": "orange",
                        "points": ["S₁ = trace,  S₂ = sum of the principal 2 × 2 minors,  S₃ = |A|."],
                        "formula": r"\lambda^3-S_1\lambda^2+S_2\lambda-S_3=0",
                    },
                ],
                "remember": ["Signs alternate: +, −, +, − in the 3 × 3 case.", "Check: the roots must add up to the trace."],
            },
            {
                "title": "Finding Eigenvectors",
                "sections": [
                    {
                        "heading": "Steps",
                        "colour": "green",
                        "points": ["1. Solve |A − λI| = 0 to get each λ.", "2. For each λ, solve (A − λI)X = 0.", "3. Any non-zero multiple of X is also an eigenvector."],
                        "formula": "",
                    },
                    {
                        "heading": "Example",
                        "colour": "purple",
                        "points": ["A = [2 1 ; 1 2] with λ = 1 and λ = 3.", "λ = 1: (A − I)X = 0 gives x + y = 0, so X₁ = (1, −1).", "λ = 3: (A − 3I)X = 0 gives −x + y = 0, so X₂ = (1, 1)."],
                        "formula": r"X_1=(1,-1),\qquad X_2=(1,1)",
                    },
                ],
                "remember": ["Eigenvectors of distinct eigenvalues are linearly independent.", "Each λ gives a whole line of vectors (its eigenspace)."],
            },
            {
                "title": "Properties of Eigenvalues",
                "sections": [
                    {
                        "heading": "Sum and product",
                        "colour": "blue",
                        "points": ["Sum of eigenvalues = trace of A.", "Product of eigenvalues = |A|."],
                        "formula": r"\sum\lambda_i=\mathrm{trace}(A),\qquad\prod\lambda_i=\left|A\right|",
                    },
                    {
                        "heading": "Other results",
                        "colour": "green",
                        "points": ["A and Aᵀ have the same eigenvalues.", "Aᵏ has eigenvalues λᵏ; A⁻¹ has eigenvalues 1/λ; A + kI has λ + k.", "A is singular ⇔ 0 is an eigenvalue.", "A triangular or diagonal matrix has its diagonal entries as eigenvalues.", "A real symmetric matrix has real eigenvalues."],
                        "formula": "",
                    },
                ],
                "remember": ["Quick check: trace and determinant must match the eigenvalues.", "A⁻¹ exists only if no eigenvalue is zero."],
            },
            {
                "title": "Cayley–Hamilton Theorem",
                "sections": [
                    {
                        "heading": "Statement",
                        "colour": "blue",
                        "points": ["Every square matrix satisfies its own characteristic equation."],
                        "formula": r"p(\lambda)=\left|A-\lambda I\right|\;\Rightarrow\;p(A)=0",
                    },
                    {
                        "heading": "Example",
                        "colour": "orange",
                        "points": ["A = [2 1 ; 1 2] has λ² − 4λ + 3 = 0.", "Replace λ by A and the constant 3 by 3I."],
                        "formula": r"A^2-4A+3I\,=\,0",
                    },
                    {
                        "heading": "Finding the inverse",
                        "colour": "green",
                        "points": ["Rearrange: 3I = 4A − A², then multiply by A⁻¹ and divide by 3."],
                        "formula": r"A^{-1}=\frac{1}{3}(4I-A)",
                    },
                ],
                "remember": ["The constant term becomes a constant times I.", "Use it for A⁻¹ and for higher powers of A."],
            },
            {
                "title": "Diagonalization and Powers of A",
                "sections": [
                    {
                        "heading": "Idea",
                        "colour": "blue",
                        "points": ["If A has n linearly independent eigenvectors, put them as the columns of P.", "Then P⁻¹AP is the diagonal matrix D of eigenvalues."],
                        "formula": r"P^{-1}AP\,=\,D",
                    },
                    {
                        "heading": "Powers",
                        "colour": "green",
                        "points": ["Raising a diagonal matrix to a power is easy: just power each diagonal entry."],
                        "formula": r"A^n\,=\,PD^nP^{-1}",
                    },
                    {
                        "heading": "Example",
                        "colour": "orange",
                        "points": ["A = [2 1 ; 1 2], P = [1 1 ; −1 1] (columns X₁, X₂), D = diag(1, 3)."],
                        "formula": r"D^n=\mathrm{diag}(1,\,3^n)",
                    },
                ],
                "remember": ["Needs n independent eigenvectors; n distinct eigenvalues guarantee it.", "A real symmetric matrix is always diagonalizable."],
            },
        ],
    },
]