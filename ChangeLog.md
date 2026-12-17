<a name="top"></a>

[<img width="700px" src="./icons_logos_banner/svg/pyPhysChemBanner.svg"/>](#top)

All notable changes to this project will be documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## **2026.12.17 [2.9.1]** "TB.ipynb (Brillouin zone & Monkhorst-Pack mesh)"

### Added
- **`TB.ipynb`**: new "Brillouin zone (BZ)" subsections for both worked lattices, built on `pyphyschemtools.TB`'s new `plot_kmesh` (≥ 0.13.1):
    - **§E.2** (2D square lattice): "Special k-points" (Γ, X, M, plotted on the band path) and "Monkhorst-Pack mesh of k-points" (`plot_kmesh(SQL, nmesh_k=(9, 9), ...)`), visualizing how the DOS mesh samples the square BZ.
    - **§F.2** (graphene): the honeycomb lattice's hexagonal BZ (`Glattice.plot_brillouin_zone()`), the Γ-K-M-Γ path drawn on it, and the Monkhorst-Pack mesh (`plot_kmesh(Glattice, nmesh_k=(6, 6), ...)`).
    - **New Exercise F.1** (DOS plot): plotting graphene's DOS at *T* = 1000 K over the full π-bandwidth and zoomed with `E_window=(-0.5, 0.5)` around the Dirac point. `plot_kdosMP`, by taking the number of electrons in the unitcell as an argument, lets students reason through why graphene is a zero-gap semiconductor and why the thermal (Fermi-Dirac) occupation straddling the vanishing DOS at the Dirac point stays weak. Solution in `SolutionsToExercises/TB/DOS_graphene.py`.
    - **§F.5** (visualizing the Bloch wavefunctions): `plot_bloch_wavefunctions_stack()` applied to graphene's two π bands at the three special *k*-points (Γ, M, K) of the Γ-K-M-Γ path, with commentary on the bonding/antibonding character read off the lobe-sign pattern on the honeycomb network — fully bonding/antibonding at Γ, the van Hove saddle point at M, and the degenerate Dirac point at K.

### Changed
- `TB.ipynb` now requires `pyphyschemtools` ≥ 0.13.1, for `plot_kmesh`, the accompanying fix to `MK` (Monkhorst-Pack mesh construction for non-orthogonal reciprocal lattices, such as graphene's), `plot_bloch_wavefunctions_stack()` used in the new §F.5 Bloch-function plots, and the updated version of `plot_kdosMP`, that takes the number of electrons (`n_electrons`) to locate the Fermi level $E_F$ and shade the occupied valence band accordingly.

## **2026.12.14 [2.9.0]** "Autoencoders"

### Added
- **`ML-Autoencoders-VAE-LLM.ipynb`** (replaces `ML-Autoencoders.ipynb`):
    - short "in a nutshell" markdown introductions added for several sections:
      visualizing reconstructions ([D.2.6]), t-SNE of the latent space ([D.2.7]),
      the model/data reload shortcut cell, and the `Sampling`/`KLDivergenceLayer`
      VAE custom layers
    - `[D.4]` (SMILES VAE): `Sampling` and `KLDivergenceLayer` redefined locally,
      so this section can be run without first running the Fashion-MNIST
      section; `KLDivergenceLayer` generalized to take a `norm_dim` constructor
      argument instead of hard-coding the Fashion-MNIST image dimensions,
      allowing reuse with `SMILESxtr.tokenSize[0] * SMILESxtr.tokenSize[1]`
    - `[D.4.2]` "Remarque" extended to describe two distinct failure modes of
      the SMILES decoder: posterior collapse (one repeated degenerate skeleton)
      and scattered syntactic invalidity (unmatched parentheses/ring-closure
      digits), the latter attributed to the decoder having no mechanism to
      enforce SMILES' global syntactic constraints
    - `[F.1.1]` (attention visualization): the 4-head overview plot now
      restricts the heatmaps to the real, unpadded token sequence (`pad_id`,
      `real_len`), matching the single-head zoom; added a markdown commentary
      on the per-head specialization observed on a sample molecule (ring-block
      attention, backbone/tail focus, diffuse/no specialization, softer
      ring-block variant)
    - **new `[F]` section**: peeking at a real pretrained LLM (distilgpt2) —
      tokenization, hidden states, and multi-head self-attention, for
      comparison with the SMILES autoencoder's own attention; uses
      `AutoModel`/PyTorch (`transformers` 5.x has dropped its TensorFlow
      model classes entirely)

### Changed
- `ML-Autoencoders.ipynb` renamed/replaced by **`ML-Autoencoders-VAE-LLM.ipynb`**

### Fixed
- **`ML-Autoencoders-VAE-LLM.ipynb`**: several missing-import and
  copy/paste errors across `[D.2]`-`[D.4]` (`normalizeImage2`, `Chem`,
  `random`, `head_to_show`, a `tsne.fit_transform` call accidentally split
  across two lines)

### Changed
- reproducibility: identified three unseeded randomness sources
  (`tokenization.__init__`'s molecule subsampling, the train/valid split,
  and `tf.random.set_seed` not covering NumPy/Python's `random`); proposed
  fixes — a `random_state` parameter on `tokenization.__init__`, `random_state=42`
  on the split, and `tf.keras.utils.set_random_seed(42)` in place of
  `tf.random.set_seed(42)` throughout

## **2026.12.14 [2.8.0]** "Hidden physics"

### Added
- **`ML-PINN.ipynb`**: new section **C.2, *Hidden physics***: the second step of
  A → B → C follows a Michaelis-Menten law, unknown to the model
    - C.2.1: simulated experiment; the concentration profiles look like those of
      two first-order steps
    - C.2.2: classical first-order fit, judged without knowing the noise ($R^2$,
      Durbin-Watson statistic with a permutation test) and with the known noise
      (reduced $\chi^2$)
    - C.2.3: PINN with a second network for the unknown rate,
      $\hat{r}_2([\mathrm{B}]) = [\mathrm{B}] \times \hat{k}_2^\mathrm{app}([\mathrm{B}])$,
      positivity and $\hat{r}_2(0) = 0$ built into the architecture; the apparent
      rate constant followed at two probe concentrations during training
    - C.2.4: the learned rate law, diagnosed without any reference law (is the
      apparent rate constant constant?), then compared with Michaelis-Menten; plot
      limited to the measured range of [B], extrapolation shaded
    - Exercise C.1: precision of the learned rate law versus noise and sampling,
      over several noise realizations; solution in
      `SolutionsToExercises/ML/PINN_hidden_physics_precision.py`
    - C.2.5: the usual path of kinetic fitting: Michaelis-Menten fit, AIC
      comparison with the first-order model; sensitivity curves; Fisher
      information and predicted precision of planned experiments, with a noise
      estimated from the residuals and proportional to $[\mathrm{A}]_0$; check
      with a simulated new experiment and a weighted joint fit; parametric
      bootstrap
- **`ML-PINN.ipynb`**: appendix D.2, derivation of the Michaelis-Menten law with
  SymPy, from the elementary steps and the quasi-steady-state approximation
- **`ML-PINN.ipynb`**: references on nonlinear pharmacokinetics (Ludden, Holford,
  Jun et al.) and on the Akaike information criterion

### Changed
- **`ML-PINN.ipynb`**:
    - A.1: why the data are simulated; three situations instead of two (forward,
      inverse, hidden physics); the forward problem presented as solving
      differential equations without integrating them
    - kinetics written in three stages throughout, in text and code: rates of the
      elementary steps, balances of the species, differential rate laws
    - part B restructured: B.3.1 *Training*, with what the loss curve tells and
      does not tell, and B.3.2 *How good is it?* (former B.4); the implementation
      of the inverse problem split into steps
    - concentrations written in mol.L$^{-1}$
- all notebooks listed in [2.7.0]: the former `add_labels` script is replaced by
  the **`add_labels_styles`** command, now distributed with **pyphyschemtools**
  (≥ 0.13.0), which
    - frames every box (thin coloured band, pale background), header and content
      in a single table, so that the boxes look the same in Jupyter and in
      Google Colab; new `empty` style, a frame without header
    - numbers sections as `B.3.2.` instead of `[B.3.2]`, which could be confused
      with concentrations; cross-references now written §B.3.2
- `PINN_reversible_step.py`: rates of the three steps named explicitly, as in
  the notebook

## **2026.11.30 [2.7.0]-[2.7.3]** "PINN"

### Added
- **`ML-PINN.ipynb`**: new notebook on **Physics-Informed Neural Networks**, applied to the consecutive first-order reaction A → B → C
    - prerequisites section: loss function, Jacobian vs gradient, backpropagation as a special case of automatic differentiation, with a hands-on `tf.GradientTape` demonstration
    - forward problem: the network is trained on the differential rate laws alone, with no concentration data; initial conditions built into the architecture (hard constraint). Results checked against the integrated rate laws, the mass balance (never imposed) and the time of maximum [B]
    - inverse problem: $k_1$ and $k_2$ recovered from 8 noisy measurements, the rate constants being trained as ordinary variables alongside the weights
    - training histories (loss, residuals, convergence of $k_1$ and $k_2$), showing Adam's overshooting spikes with a constant learning rate and their removal with a decaying one, and the network fitting the noise at the expense of the physics
    - appendix deriving the integrated rate laws with SymPy, including the $k_1 = k_2$ case
    - an honest assessment of what PINNs bring: on this toy problem, classical ODE solvers and least-squares fits do better; the approach pays off for PDEs, sparse or indirect data, and partially unknown physics, with selected applications in electrochemistry, transport and batteries

- **`ML-PINN.ipynb`**: exercises added
    - after the `GradientTape` demonstration: an exercise computing the residual of $dy/dt = -2y$, then the second and third derivatives of its solution with nested tapes, as in the training function of the PINN. Solution in `SolutionsToExercises/ML/PINN_GradientTape_residual.py`
    - the *Play with the current model* application turned into an exercise, its references to sections fixed (`[B.3]`, `[B.5]`) and aligned with the current variable names (`n_data`, `noise_std`, `lambda_data`)
    - solution to question 2 (`PINN_least_squares_fit.py`): least-squares fit of the integrated rate laws with `curve_fit`, for decreasing data quality, with error bars from the covariance matrix
    - solution to question 4 (`PINN_reversible_step.py`): A ⇌ B → C, the three rate constants recovered at once, with reproducible simulated data, progress printed every 500 epochs, and a comparison with a classical fit on the same data. Both methods agree; the strong correlation between $k_1$ and $k_{-1}$ (about +0.88) explains why these two constants are the least well determined

### Changed
- in the **`add_labels`** script:
    - the label of the `intro` / `introE` boxes renamed from *📖 Introduction* to **📖 En bref** / **📖 In a nutshell**: these boxes hold context, descriptions or course reminders as often as actual introductions
    - new `LEGACY` dictionary listing former label texts, which are recognised and replaced by the current label — renaming a label therefore no longer leaves the old one behind in boxes that were already labelled
    - applied to `ML-10algorithms-AppliedToChemistry.ipynb`, `PPCL.ipynb`, `ML-2DCNN.ipynb`, `ML-Integrity_Ethics_Fairness.ipynb`, `ML-Glossary.ipynb`, `MolecularRepresentations.ipynb`, `DS4B-CO2_solubility-ANN.ipynb`, `DS4B-BasicsOfANN.ipynb`, `ML-TCCM-Aspet2026.ipynb` and `ML-PINN.ipynb`

## **2026.11.24 [2.6.9] "HW3"

- **`ML-TCCM-HW3.ipynb`** made available (for the TCCM Aspet 2026 school)
- **`ML-PINN_dev.ipynb`** still in extensive development

## **2026.11.24 [2.6.8] "backpropagation"

### Fixed

- Added `from rdkit.Chem.Draw import IPythonConsole` in **`MolecularRepresentations.ipynb`**. Without it, molecules are displayed as `<rdkit.Chem.rdchem.Mol at 0x...>` on a fresh runtime, since the import is what registers RDKit's renderer with IPython. SVG rendering enabled, and default molecule size set

### Added 

- Added a section introducing **backpropagation** in **`DS4B-BasicsOfANN.ipynb`** (§B.2.2), with the derivatives written out explicitly for the two parameters of the perceptron, and a `rqE` box distinguishing backpropagation (which computes the gradients) from the optimizer (which uses them)
- New notebook **`ML-PINN_dev.ipynb`**: Physics-Informed Neural Networks, applied to the consecutive reaction A → B → C. Forward problem (solving the rate equations with no data at all, mass balance recovered to 1e-3) and inverse problem (k1 and k2 recovered from 8 measurements with 2% noise). Initial conditions hard-wired into the architecture rather than added as a penalty term
- `plotModel` added to **pyphyschemtools**: saves a keras model diagram to a folder, which is created if needed, and displays it at a readable size. `MODELS_PATH` now accepts a `str` as well as a `Path`

### Changed
- The talktorial list of **`ML-TCCM-Aspet2026.ipynb`** now renders correctly on Google Colab. Colab's markdown sanitizer discards `<style>` blocks and overrides inline `style` attributes on links, so the flexbox layout and the font, weight and colour settings were silently dropped. Replaced by inline images with legacy `<font>` markup, which survives sanitization. Added the **`ML-10algorithms-AppliedToChemistry.ipynb`** entry, with its icon

## **2026.11.22 [2.6.1] - [2.6.4]** "TB & TCCM school"

### Added
- **`ML-SHAP-MNIST.ipynb`**: new notebook on CNN explainability, split out of `Sandbox.ipynb` and translated into English. Applies SHAP (`GradientExplainer`, `DeepExplainer`) and Integrated Gradients to CNNs trained on MNIST, with attribution maps overlaid on the digits, and a reusable `ShapVisualizer` class. Needs no file from the repository: MNIST is downloaded by `kerfrom rdkit.Chem.Draw import IPythonConsole{as.datasets`, hence `setup_environment(ML=True, clone_repo=False)`. It is the companion of the SHAP section of `ML-2DCNN.ipynb`, which now links to it
- **`PPCL.ipynb`**: the 17 exercise solutions switch from `%load` to `get_sol2ex`
    - `# %load ./SolutionsToExercises/PPCL/*.py` replaced by `# get_sol2ex('SolutionsToExercises/PPCL/*.py')`, which fetches the solution file (local copy if present, otherwise from GitHub) and inserts it as a new cell instead of overwriting the calling cell — the latter can therefore be re-run freely
    - the 17 `solE` boxes rewritten accordingly, and they now ask for the cell to be run **with Ctrl+Enter**: the new cell is created below whichever cell holds the focus, so Shift+Enter — which moves the focus on before the payload arrives — drops the solution one cell too far down
    - `FiguresCreatedInNotebooks/` created in the setup cell, so that the two `plt.savefig` calls no longer fail on a bare virtual machine. The calls themselves are deliberately left as plain matplotlib rather than routed through `save_fig`: in a first-level tutorial, the full path in sight is worth more than the convenience
    - the six markdown figures given as local relative paths converted to raw GitHub URLs
    - the *Interactive matplotlib plots* section made environment-aware: `ipympl` is not available on Colab, so the backend falls back to `inline` there, with a message saying why, and a following cell restores `%matplotlib inline` for the rest of the notebook — `%matplotlib widget` otherwise stays active and would affect every later plot, including the `plotA` and `plotB` exercises. Exercise 6 now asks for the interactive widget *if the environment supports it*

### Changed
- **`ML-TCCM-Aspet2026.ipynb`**:
    - the *Data Literacy* bullet now states that, with generative AI, reading someone else's code critically matters more than writing it from scratch
    - homework: the requirements on comments and organization merged into two explicit criteria — the notebook is expected to read as a structured, chaptered, self-explanatory document, and a large share of the mark depends on it
    - homework: a Colab link may now be provided in addition to the zip file, the zip remaining the submitted work of record
    - figures and captions re-centred with a plain `<div style="text-align:center">`, the `<figure>` / `<figcaption>` pair being overridden by the notebook stylesheet
- **`Sandbox.ipynb`**: the SHAP/MNIST section moved out to `ML-SHAP-MNIST.ipynb`; the notebook now holds only the PDF-to-RDF and KORD sections, and switches to `clone_repo=True`, which its local data files require
- Google Colab compatibility, across the teaching notebooks:
    - markdown figures given as local relative paths converted to raw GitHub

## **2026.11.21 [2.6.0]** "TB & TCCM school"

### Changed
- **`MolecularRepresentations.ipynb`**: Google Colab compatibility added (`get_data(...)` replacing hardcoded local paths); new **TMAP** section (tree-map visualization of chemical space) with a worked application on the ESOL solubility dataset
- in the **`add_labels`** script:
    - `appE` and `introE` added to `LABELS` — the English callout boxes were silently left unlabelled, hence invisible on Google Colab where the CSS is not loaded
    - `open_tag()` now accepts spaces around the `=` of the class attribute (`<div class = "introE">`), a variant present in several notebooks and until now skipped without warning
    - end-of-run report listing every `<div>` class covered by no label rule, with its occurrence count and its `title=` attribute when it has one — those boxes stay silent on Colab, so they should not go unnoticed

### Added
- new notebook for the TCCM school in Aspet (23-27 November 2026): banner header and a linked list (with icons) to the notebooks used during the session — `PPCL.ipynb`, `MolecularRepresentations.ipynb`, `DS4B-BasicsOfANN.ipynb`, `DS4B-CO2_solubility-ANN.ipynb`, `ML-2DCNN.ipynb` — plus two appendices, `ML-Integrity_Ethics_Fairness.ipynb` and `ML-Glossary.ipynb`
- `colab_init.get_sol2ex(file, repo="pyPhysChem", branch="main")`: fetches an exercise-solution file (local copy if present, otherwise downloaded from GitHub, same logic as `get_data`) and inserts its content as a **new cell right below** the calling one — unlike `%load`, the calling cell itself is left untouched, so it can be re-run freely while a solution file is still being written and has not yet been pushed to GitHub
- **`ML-TCCM-Aspet2026.ipynb`**: homework section — a master-level project on **blood–brain barrier (BBB) permeability**: students compile and curate their own SMILES + permeability dataset, compute RDKit descriptors, explore it with TMAP (including a confrontation with Lipinski's and Veber's rules), then train a model on Morgan fingerprints (2048 bits, radius 3) to predict permeability and interpret it with SHAP
- **`clear_outputs`** script: shell script clearing all outputs and execution counts of notebooks, in place. Takes either notebook paths or a **named group** (`Aspet2026`, `dev`, ... defined in the script), the two being mixable; lists the targets and asks for confirmation before acting, since the operation is irreversible
- **`rename_classes.py`** script: renames the French callout classes of markdown cells to their English variant (`rq`→`rqE`, `sol`→`solE`, `intro`→`introE`, `app`→`appE`), leaving `rqT`, `introT` and the already-English classes untouched. Idempotent, so it is safe to re-run

### Changed
- **`DS4B-CO2_solubility-ANN.ipynb`**: substantial update
    - new section on data-quality auditing: detection and cleaning of duplicate/conflicting entries in the raw dataset
    - the *k*-fold cross-validation now keeps the best-performing fold (highest validation R²) instead of the last one by construction
    - several bug fixes: Pearson's *r* mistakenly used in place of the true R² in a few cells, a NumPy broadcasting bug in the residuals calculation, a deprecated `plotly.offline` API, a pandas Copy-on-Write `ChainedAssignmentError`
    - new SHAP (SHapley Additive exPlanations) interpretability section: global and local feature importance, with an empirical, model-free check of the Tf2N anion's effect on CO<sub>2</sub> solubility
    - new take-home message section
    - Google Colab compatibility added (`colab_init.py`-based setup)
- **`ML-2DCNN.ipynb`**: Google Colab initialization cell added (same `colab_init.py`-based remote setup as the other notebooks)
- **`ML-Integrity_Ethics_Fairness.ipynb`**: the markdown figure now points to a raw GitHub URL instead of a local relative path, so it also displays on Google Colab without cloning the repo
- exercise-solution hint boxes (`<div class="sol">`) reworded across the teaching notebooks to describe the new `get_sol2ex(...)` workflow, replacing the previous `%load ./SolutionsToExercises/...` instructions (which required running the cell twice and erased its content on load)
- **`MolecularRepresentations.ipynb`**: Google Colab compatibility added (`get_data(...)` replacing hardcoded local paths); new **TMAP** section (tree-map visualization of chemical space) with a worked application on the ESOL solubility dataset
- **`ML-10algorithms-AppliedToChemistry.ipynb`**: Google Colab compatibility added (`get_data(...)` replacing the hardcoded `./ML-data/10algos/*.csv` paths); `intro`/`introT` callout boxes converted to `introE`, the `introT` titles being rewritten in bold inside the box
- **`DS4B-BasicsOfANN.ipynb`**: Google Colab compatibility added (`get_data(...)` for `DS4B-iris-data/iris.csv`, and markdown figures now pointing to raw GitHub URLs instead of local relative paths); `intro`/`introT` callout boxes converted to `introE`, the `introT` titles being rewritten in bold inside the box
- 
### Fixed
- `print` and `plt.show()` commands added in **`TB.ipynb`** (tight-binding)
- **`colab_init.py`**: a missing `:` in the `ml_dict` dictionary literal (`"pydot", "pydot"` instead of `"pydot": "pydot"`) was a Python `SyntaxError` — since the Colab setup cells `exec()` the whole file at once, this made the setup fail entirely for **every** notebook fetching `colab_init.py` on Google Colab, not just the `ML=True` branch

## **2026.11.05 [2.5.0], [2.5.1], [2.5.2], [2.5.3]** "colab /optional cloning"

### Added
- **`MolecularRepresentations.ipynb`**: new "Chemical reactions (reaction SMILES)" subsection after substructure search / SMARTS, before Morgan fingerprints.
    - Literal reaction SMILES (`esterification`) and a worked example showing it only reliably matches the exact reactants it was built from.
    - Generic SMIRKS esterification template (`esterification_smirks`, atom-mapped) applied to two independent acid/alcohol pairs (ethanol + acetic acid, propanol + benzoic acid), illustrating proper substituent carryover via atom mapping.
    - Closing remark on the single-step / non-organometallic scope of reaction SMILES.

### Changed
- **`TB.ipynb` (tight-binding)** can now run on Google Colab

## **2026.10.20 [2.4.3]-[2.4.9]** "colab /optional cloning"

### Added
- `colab_init.get_data(file, repo="pyPhysChem", branch="main", source="auto", force=False, single=True, verbose=True)`:
  fetches a data file on demand. `file` is the path relative to the repo root
  (e.g. `"ML-data/Titration/Titration_KMnO4.xlsx"`). A local copy is used if it exists; otherwise the file is
  downloaded from GitHub (raw URL), so the repo no longer needs to be cloned just to access `ML-data/`,
  `Molecules-data/`, etc.
- `get_data(source="colab")`: opens the Google Colab upload button and returns the path of the uploaded file
  (or a list of paths with `single=False`), ready for `pd.read_excel(...)`. Raises an explicit `ImportError`
  outside Colab. The file is written to disk under its original name, so the returned path is always valid.
- new `Ato1PS.ipynb`, based on `ULR_DigitalChem1.ipynb` (chapters A & B)

### Changed
- `colab_init.setup_environment()` takes a new `clone_repo` keyword argument (default `True`) that makes the
  `git clone` of `pyPhysChem` on Google Colab optional. Notebooks that only need `pyphyschemtools` plus a few
  data files call `setup_environment(ML=False, clone_repo=False)`, which noticeably shortens the Colab startup.
- `ULR_DigitalChem1.ipynb`: all local relative paths (`ML-data/...`, `Molecules-data/...`) now go through
  `get_data(...)`; images (Aspirin, RDKit, boxplot) use raw GitHub URLs; links to `colab_vs_local.md` and the
  DS4B notebooks point to GitHub. A new "Remarque" box explains `get_data` to students.
- `DS4B-Iris1.ipynb`, `DS4B-Iris2.ipynb`: ran `add_labels.py`, which inserts coloured labels/icons
  (Hint, Remark, Answer, Introduction...) in the styled `<div>` blocks and numbers section headings and
  exercises (`[A]`, `[A.1]`...), so they remain readable where the CSS is not loaded (e.g. Google Colab).
- `ULR_DigitalChem1.ipynb`: the links to `DS4B-Iris1.ipynb` and `DS4B-Iris2.ipynb` now offer two options:
  open locally, or open on Colab (badge).

## **2026.10.17 [2.4.0], [2.4.1], [2.4.2]** "ULR_DigitalChem1, make_student, numbering"

### Added

- **New notebook `ULR_DigitalChem1.ipynb`**: L3 "Digital chemistry" TD/TP (in French), built on
  `pyphyschemtools`. Physical constants and units (`scipy.constants`, `PhysicalQuantity`), isotopes,
  hydrogen atom and atomic orbitals (`AO`), periodic properties (`TableauPeriodique`), molecules from
  SMILES and Lewis structures (`easy_rdkit`), 3D structures (`molView`), molecular symmetry and point
  groups (`symmetry`, `MolSym`), Hückel π MOs (`HMO`) and their symmetry.
    - The master copy with the solutions, `ULR_DigitalChem1-dev.ipynb`, is not published (`*-dev`
      notebooks are not pushed to GitHub); the student version is generated with `make_student.py`.
    - Labels of the `<div>` blocks (Exercice, Indice(s), Remarque...) added with `add_labels.py`,
      so that they are displayed where the CSS is not loaded (Google Colab).

- **New script `make_student.py`**: builds the student version of a teaching notebook from its
  `-dev` master copy (`name-dev.ipynb` → `name.ipynb`), or a correction (`--corrige` →
  `name-corrige.ipynb`).
    - In each code cell, the code after a start marker (`# Entrez le code python`,
      `# Ajoutez votre code ici`, `# Enter your code here`...) is erased, down to an end marker
      (`# FinSol`, `# Fin de la solution`, `# EndSol`...) or to the end of the cell; the code before
      the marker (code given to the students) and after the end marker is kept. Cells starting with
      `# Démo` / `# Demo` are kept in full.
    - Markers recognized whatever the case, accents, number of `#` and spaces; French and English.
    - `<div class="sol">` / `<div class="solE">` blocks removed from the markdown cells.
    - All outputs, execution counts and saved widget states cleared (the outputs give the solutions
      away; the notebook goes from 74 MB to 0.1 MB).
    - Interactive mode: each code cell without marker is shown, and the user tells whether it is a
      solution (s), a demo (d) or leaves it as is (Enter); the marker is then added in the `-dev`
      notebook itself (after a timestamped backup), so the question is not asked again.
      `--no-ask`: report only; `--lang Fr|En`: language of the added markers (default: detected).
    - Final report of the code cells without marker (kept in full), with their number, section
      title and first line.

- in **`add_labels.py`**: automatic numbering of section headings and exercises.
    - Section headings (`##` to `######`) numbered `[A]`, `[A.1]`, `[A.1.1]`, `[A.1.1.a]`,
      `[A.1.1.a.i]` (uppercase letter, numeric, numeric, lowercase letter, lowercase roman),
      inserted or updated at the start of the heading text.
    - `<div class="ex">` / `<div class="exE">` (exercises) share a single counter numbered
      `[A.1]`, `[A.2]`... reset to 1 at each new top-level (`##`) section; the label
      (`📝 Exercice`/`Exercise`) is computed per occurrence instead of fixed.
    - Idempotent: an existing `[...]` section or exercise number is detected and replaced, not
      duplicated — safe to re-run after sections are reordered, added or removed.

## **2026.09.15 [2.3.11]** "Ato1PS(6)"

### Added

- short applications in `Ato1PS.ipynb`

## **2026.09.25 [2.3.10]** "Ato1PS(5)"

### Added

- short applications in `Ato1PS.ipynb`

## **2026.09.15 [2.3.9]** "Ato1PS(4) & Ato1PS(5)"

### Added

- short applications in `Ato1PS.ipynb`

## **2026.09.10 [2.3.7-2.3.8]** "Ato1PS(3)"

### Added

- short applications in `Ato1PS.ipynb`

## **2026.09.04 [2.3.6]** "Ato1PS(2)"

### Added

- in `Ato1PS.ipynb`:
    - Lyman, Balmer... series
    - analytic calculation for H of <psi_100|H|psi_100>/<psi_100|psi_100>, using the SymPy library

## **2026.09.04 [2.3.2, 2.3.3, 2.3.4, 2.3.5]** "Ato1PS"

### Added

- `Ato1PS.ipynb`: new numerical support notebook for atomic chemistry ("Ato 1 Parcours Spéciaux"): isotopes, energy levels of H/hydrogenoids, Rydberg transitions (numerical + SymPy). A working document for teachers and students at the University of Toulouse, France. Work in progress.

## **2026.09.02 [2.3.1]** "PPCL: beginner-friendly additions (3)"

### Changed

- `add_labels.py`: labels switched to `<table bgcolor>` so backgrounds render on Google Colab too (not just Jupyter).

## **2026.09.01 [2.3.0]** "PPCL: beginner-friendly additions (2)"

### Changed

- In ["Python in the Physical Chemistry Lab (PPCL) in a nutshell"](./PPCL.ipynb) notebook:
    - array-creation functions (`np.arange`, `np.linspace`, `np.zeros`, `np.ones`) with a note on `arange` vs `linspace`
    - new *Reading data files with pandas* section (`pd.read_csv`, DataFrames, access by column name), presented as the fundamental data-science tool to read, organise and transform tables, alongside the existing `genfromtxt` section
    - clarified in the *How to use this notebook* intro the role of the *Applications* as advanced code to be understood rather than written from scratch
    - note that function argument names are free and local in scope (illustrated with a deliberately silly `banana`/`gizmo` example)
    - discrete-sampling application (markers, effect of the number of points on plotting and on numerical-integration accuracy)
    - new "Getting started with... Google Colab" section and new companion video

### Added
- new `add_labels.py` utility: inserts a bold label with an icon (📌 In a nutshell, 💡 Hint, 📝 Exercise, 🚀 Application, ⚠️ Pay Attention, 🔑 Solution) at the start of styled `<div>` blocks (`intro`, `hint`, `exE`, `app`, `rqE`, `sol`), so the labels stay visible where the CSS is not loaded (e.g. Google Colab). Each div is processed independently and already-labelled divs are skipped (no duplication); a new notebook is written, leaving the input unchanged. Includes a `--help` message listing the current labels.

## **2026.08.31 [2.2.26 & 2.2.27]** "PPCL: beginner-friendly additions"

### Changed

- In ["Python in the Physical Chemistry Lab (PPCL) in a nutshell"](./PPCL.ipynb) notebook:
    - new *How to use this notebook* intro, laying out the write / understand-the-spirit / think-critically philosophy (reading and judging code in the age of AI-generated code)
    - new *Survival kit* and *Usual mistakes and how to solve them* subsections (kernel memory, cell execution order, accumulating variables, overwriting imported names)
    - explanation of the import mechanism (module vs alias) and a note on why libraries are re-imported across sections in this notebook
    - new coverage of zero-based indexing/slicing, `**`/`//`/`%`, `=` vs `==`, and a *Dictionaries* subsection
    - new exercises (array slicing with `np.log`, dictionary of solvent boiling points) and self-check targets on existing exercises
    - `quad` introduced alongside `simpson`/`trapezoid` (integrating a function vs. integrating samples), with a chemistry example (ΔH from heat capacity); note on numerical derivatives (`np.gradient`, `sympy.diff`, `scipy.differentiate.derivative`)
    - note that the companion video is chaptered, with a clickable timeline
    - basic hands-on exercises at the end of the notebook

## **2026.06.15 [2.2.25]** "DSCN: translation in English of the solutions to the exercises"

## **2026.06.15 [2.2.21-2.2.24]** "DSCN & intro.pdf"

### Changed

- `OrNano2026.ipynb` now comes with an English counterpart and it is renamed `DSCN.ipynb` (DataScience for Chemistry in a Nutschell)

## **2026.06.09 [2.2.19-2.2.20]** "BasicsdOfANN and MolecularRepresentations can now be run in Google Colab"

### Changed

- copied the Google Colab Initialization developped for the OrNano Cargese School in `DS4B-BasicsOfANN.ipynb` and in `MolecularRepresentations.ipynb`
- `MolecularRepresentations.ipynb` now uses the `pyphyschemtools` library, in particular its `molView` class

## **2026.05.07 [2.2.18]** "CTM & ReadTheDocs"

### Changed

- introduced in `ChimieTheoEtModelisation.ipynb` links to the code source in ReadtheDocs rather than github

## **2026.04.13 [2.2.17]** "Conv1DCNN"

### Changed

- `ML-1DCNN.ipynb` adapted to the new `ML-data/RDFs/simulRDF/` data set, and attempt to develop a third model that mixes a PDF signal and its first derivative

## **2026.04.12 [2.2.16]** "AuNP RDF data fixed"

### Fixed

- `ML-data/RDFs/simulRDF/` data simulated again (data augmentation was wrong: same signal was reproduced 20 times!)

## **2026.04.12 [2.2.13]** "Cargese. Lecture"

### Added

- new `ML-Slides/Cargese.pdf` lecture

## **2026.04.09 [2.2.12]** "New AuNP RDF data"

### Added

new Author, Sara Mokhtari

### Changed

- replaced `ML-data/RDFs/simulRDF/` data, with those calculated with DebyeCalculator

## **2026.04.05 [2.2.11]** "cargese refinement"

### Changed

- `OrNano2026.ipynb` notebook updated with new questions

## **2026.03.02 [2.2.6 > 2.2.10]** "cargese + Add display_pdf function"

### Added `OrNano2026.ipynb` notebook: 🧪 Machine Learning in Analytical Chemistry
A comprehensive introductory notebook on Machine Learning (ML) applied to analytical chemistry (Wine Quality/Classification dataset).

* **Transferable Framework**: Designed as a modular template applicable to various physicochemical datasets (spectroscopy, chromatography, etc.).
* **Google Colab Ready**: Fully compatible with the new cloud initialization system for instant execution without local setup.
* **Core Curriculum**:
    * **Exploratory Data Analysis (EDA)**: Correlation matrices and data distribution.
    * **Dimensionality Reduction**: Principal Component Analysis (PCA) to visualize chemical variance and clustering.
    * **White-Box Modeling**: Implementation of **Decision Trees** for transparent, rule-based chemical classification.
    * **Non-Linear Modeling**: Implementation of **XGBoost** for high-accuracy classification.
    * **Advanced Interpretability**: Full integration of **SHAP (Shapley Additive Explanations)** to deconstruct XGBoost model decisions into physical chemical influences.

### Added 
* **Hybrid PDF Rendering**: Added `display_pdf()` to the `colab_init.py` core utility script.
    * **Smart Detection**: Automatically switches between local file rendering and Google Docs Viewer for Colab compatibility.
    * **Remote Fallback**: Ensures slides are accessible via GitHub even if local files are missing.
* **Unified Setup**: Consolidated environment initialization and document visualization into a single remote-loadable script.

## **2026.03.02 [2.2.5]** "Google Colab"

### [2.2.5] - 2026-03-02

#### 🚀 Environment & Infrastructure
* **Cloud-Ready Environment Bootstrap**: Implementation of a new automated setup system (`colab_init.py`) designed for seamless switching between Google Colab and Local environments.
* **Dynamic Dependency Management**: Integrated a remote initialization script to handle automatic installation of `pyphyschemtools` and the Machine Learning stack (TensorFlow, Keras, Scikit-Learn, SHAP).
* **Notebook Integration**: Deployment of the new setup cell and "README first" User Interface component in:
    * `PPCL.ipynb`
    * `ChimieTheoEtModelisation.ipynb`

#### 📖 Documentation & User Experience (UX)
* **Interactive Onboarding**: Added a dedicated guide [**Colab vs Local**](./colab_vs_local.md) to help users choose the best execution mode.
* **One-Click Deployment**: Added an official **"Open in Colab" badge** to the notebook header, allowing users to trigger a cloud session instantly from the GitHub repository.

## **2026.02.19** "pyphyschemtools paradigm fixes & shap initjs"

### Fixed
* Migrated the core timing reference functionss from `vID.chrono` to `t4pPC.chrono` across all the following Jupyter Notebooks (executed global string replacement to ensure compatibility with the updated `pyphyschemtools`).
    - `DS4B-BasicsOfANN.ipynb`
    - `DS4B-Appendix.ipynb`
    - `DS4B-CO2_solubility-ANN.ipynb`
    - `DS4B-Iris3.ipynb`
    - `DS4B-IrisUML.ipynb`
    - `ML-1DCNN.ipynb`
    - `ML-Autoencoders.ipynb`
    - `ML-RNN.ipynb`
    - `ML-TCCM-HW1-solution.ipynb`
* **javascript rendering issue with `shap.plots.force` in `DS4B-Iris4.ipynb`**:force plots failed to display in Jupyter Notebooks due to improper JavaScript initialization and the necessity to introduce `display`. 

## **2026.02.09 [2.2.3]** "git_push"

### Changed
- **Management**: Updated `git_push` automation script to support English technical comments and automated Semantic Versioning (Major/Minor/Patch).
- **Branding**: Unified versioning format across GitHub and Zenodo by removing the 'v' prefix.

## **2026.02.09 [2.2.2]** "requirements & README"

### Added
- **Infrastructure**: Full integration of the `pyphyschemtools` library as the core dependency via `requirements4pyPhysChem-LastVersion.txt`.

### Changed
- Updated the main `README.md` (English/French) to reflect the use of the `pyphyschemtools` API as the primary engine for spectral calculations and utilities.
- Improved the "Library Installation" section to include `pyphyschemtools` API management via PyPI, with a link toward its own documentation

## **2026.02.02. release 2.2.1**
### Fixed
- former `./config/img` and `./config/svg` folders, moved to to new `pyphyschemtools` project have been reintroduced in a new `icons_logos_banner` folder, mainly for displaying the banner in the markdown files

## **2026.02.02. release 2.2.0**
### Changed
- `tools4pyPhysChem` is now an independent library
    - it can (must!) be installed with pip, under the `pyphyschemtools` name:
      ```bash
      pip install pyphyschemtools
      ```
    - commands:
      ```python
      import pyphyschemtools as t4pPC
      t4pPC.init()
      ```
- each jupyter notebook has been changed accordingly
    - first cell replaced with:
      ```python
      import pyphyschemtools as t4pPC
      from pyphyschemtools import fg, hl, bg, color
      t4pPC.init()
      %matplotlib inline
      # the next commands are optional
      #cancel the "last show-up" behaviour of Jupyter notebooks
      from IPython.core.interactiveshell import InteractiveShell
      InteractiveShell.ast_node_interactivity = "all"
      ```
    - final command, `vID.end(cwd0)` has been replaced with `t4pPC.end()`

## **2026.01.25. unreleased version**
### Added
- **Self-Aware Resource Mapping**: The library now automatically finds its own CSS and SVG files using internal paths (`_PKG_PATH`).
- **Session Timer**: Added an automatic timer that starts at `init()` and reports total duration at `end()`.

### Changed (Major Architecture Update)
- **Modularization**: The legacy standalone script `tools4pyPhysChem.py` has been replaced by a formal package structure in the `tools4pyPhysChem/` directory.
- **Automated Resource Management**: Removed all manual path handling (`sys.path.append`, `cwd0`). The library now uses **self-aware mapping** (`_PKG_PATH`) to locate its own CSS and SVG resources internally.
- **Unified Entry Point**: All tools (Spectra, ML, 3D, and UI) are now centralized under the `t4pPC` namespace via `__init__.py`.
- **Simplified Notebook Setup**: 
    - **Before**: 10 lines of code to handle paths and imports.
    - **Now**: 2 lines (`import tools4pyPhysChem as t4pPC` and `t4pPC.init()`).

## **2025.10.07 unreleased version**
### added
- new [Evaluation Survey](ML-AssessmentFallSchool.ipynb) notebook, created at the occasion of the Nino Fall School on AI (GDR CNRS)

## **2025.10.06 unreleased version** 
### added
- new `Books_HG` folders, by Prof. H. Gérard (Sorbonne Université, LCT) for the Nino Fall School, that contains notebooks aiming at introducing the basics of ML

## **2025.10.04 unreleased version** 
### changed
- Few details of the new notebooks in the `ImageProcessing` folder

## **2025.10.03 unreleased version** 
### added
- new [ML glossary notebook](ML-Glossary.ipynb) 

## **2025.10.02 unreleased version** 
### added
- new notebooks in the `ImageProcessing` folder. Author: S. Cayez, LPCNO, Toulouse, France.
- new co-author of pyPhysChem: S. Cayez
- new XAI analyzis with SHAP, in the [2D Convolutional Neural Networks (CNN) notebook](ML-2DCNN.ipynb)

### changed
- *Building a fashion image classifier using the Keras sequential API* section of the [2D Convolutional Neural Networks (CNN) notebook](ML-2DCNN.ipynb) has been deleted (still available in the v1 development version)
 
## **2025.10.01 unreleased version** 
### added
- new algorithms are illustrated in [Top 10 Machine Learning Algorithms For Beginners, Applied to Physics and Chemistry Problems: Supervised, and More](ML-10algorithms-AppliedToChemistry.ipynb): Decision Trees, Random Forrests, XGBoost, SVM, KRR, Ridge Regression (author: S. Christodoulou)

## **2025.09.29 unreleased version** 
### changed
- significant improvement of the [2D Convolutional Neural Networks (CNN)](ML-2DCNN.ipynb) notebook: new comments and self-learning text everywhere, with the exception of the *Building a fashion image classifier using the Keras sequential API* section
- [1D Convolutional Neural Networks (CNN)](ML-2DCNN.ipynb) notebook
    - self-learning improved as well, with new figures.
    - experimental g(r) changed as a kind of RDF profile, in line with the *in silico* RDF profiles, see Appendix

## **2025.09.23 unreleased version** 
### changed
- `README.md`: clarification of how to move to a subfolder within a Linux terminal of windows powershell (*i.e.* with the `cd` command)

### added
- new [`MolecularRepresentations-Nano.ipynb` notebook](./MolecularRepresentations-Nano.ipynb)
- basic exercices in [`MolecularRepresentations.ipynb`](./MolecularRepresentations.ipynb)

## **2025.09.16 unreleased version** 

### added
- how to save an svg file with rdkit in `MolecularRepresentations.ipynb`

## **2025.09.12 unreleased version**

### changed
- `requirements4pyPhysChem-LastVersion.txt` updated
- `ChimieTheoEtModelisation.ipynb`:
    - in `mendeleev`, ionization energies are uploaded with `fetch_ionization_energies(degree = 1)` instead of `fetch_table()`. Appropriate call is done in `TableauPeriodique.patch_elements()`
    - `easy_rdkit` class.
        - `atom.GetImplicitValence()` is deprecated in new versions of `rdkit`. Must be replaced with `atom.GetValence(rdkit.Chem.rdchem.ValenceType.IMPLICIT)`
        - new `show_Lewis` option: Analyzis of the Lewis structure and addition of LP (lone pairs) or [] (electron vacancy) symbols, if relevant. 

## **2025.07.27 unreleased version**

### added

In a [Top 10 Machine Learning Algorithms For Beginners: Supervised, and More](./ML-10algorithms.ipynb) notebook, that was previously unreleased:

- Linear regression completed with:
    - Visualization of linear regression coefficients as a horizontal bar chart (`Feature vs Coefficient`)  
    - Caption and commentary explaining that interpretability assumes a valid linear model, which may not hold in this case  
    - Associated illustration of the coefficients' magnitudes and signs
- Sci-fi themed 42 illustration (Deep Thought) to enrich the notebook visually
- Logistic regression completed with:
    - an introduction
    - logistic regression principles
    - sigmoid function
    - 2D plots of decision surface and boundary using synthetic data
    - confusion matrix and ROC curve

## **2025.07.23 unreleased version**
### added
- Jupyter [notebook on Bayesian probabilities](./Bayesian_DoE.ipynb). Basic introduction and illustration of Bayesian inference with dice: hypothesis comparison (fair vs. loaded toward 6), posterior updates with sequential data, and interpretation of model selection when the truth is not among proposed hypotheses.
_Now included in the [table of contents](./TOC.ipynb)._

### changed
- The layout of the [table of contents](./TOC.ipynb) has been slightly improved
- In ["Python in the Physical Chemistry Lab (PPCL) in a nutshell"](./PPCL.ipynb) notebook, the sentence "Want to see a possible answer? Uncomment the # %load ./SolutionsToExercises/... command below" has been completed with "and then run the content of the cell"

## **2025.06.16 unreleased version**
### changed
- banner updated with the new logo of the "Université de Toulouse"

## **2025.03.18 unreleased version**
### added
- link toward two installation videos now given in README.md
- linkl toward a video associated to PPCL in a nutshell now given in the introduction of ["Python in the Physical Chemistry Lab (PPCL) in a nutshell"](./PPCL.ipynb) notebook

## **2025.03.12 unreleased version**
### changed
- [Easter Egg notebook](./EasterEgg.ipynb), aka TDDFT notebook:
    - minor modification of the functions
    - short introductory lecture to TDDFT calculations and to the simulation of UV-visible spectra (thank you ChatGPT...)
    - new application to ZnTPP (2024-2025 project of M1 students)
    - introduction of calls to `rdkit` and `py3Dmol` in the ZnTPP case
- update of the `.gitignore_base` file

## **2025.02.25 release 2.1.0**

### added
- new `cleanReq` and `git_push` bash utilities
- python in-house `pipManagement.py` utility (version 20250225)
- orcid identifier of S. Christodoulou in the CITATION.cff file

### changed
- [iris3 notebook](./DS4B-Iris3.ipynb)
    - the `data_train` is now sampled with a fixed value of the `random_state` variable
    - the ANN model has been saved again
- `requirements4pyPhysChem-LastVersion.txt` made from `20250225T134429requirements_ML.txt`, using `cleanReq`
- new illustration in the [XAI iris4 notebook](./DS4B-Iris4.ipynb) notebook made by ChatGPT, after [The Thinker, by Auguste Rodin](https://en.wikipedia.org/wiki/The_Thinker)

### fixed
- [XAI iris4 notebook](./DS4B-Iris4.ipynb) adapted to run with the 0.46.0 version of the shap library (2024-06-27), that added compatibility with recent version of numpy and tensorflow. (NB. big changes needed after shap 0.45.0 -2024-03-08- a fairly significant release containing a number of breaking changes)

## **2024.11.10 unreleased version**
### added
- Great Britain flags added to better identify the English parts in `README.md`
- ChatGPT image added in the introduction of the [Chimie Théorique et Modélisation : modèles simples](./ChimieTheoEtModelisation1-v0.ipynb) notebook
- new *getting started with Jupyter notebooks and Jupyter-lab* section in the ["Python in the Physical Chemistry Lab (PPCL) in a nutshell"](./PPCL.ipynb) notebook

## **2024.11.06 release 2.0.5**

### changed
- the `CITATION.cff` file has been rewritten due to an unresolved synchronization issue with Zenodo caused by the previous version

## **2024.11.06 release 2.0.0**

### changed
- `README.md` thoroughly updated: now includes an installation process for a Python distribution based on  `miniconda`
- new `requirements4pyPhysChem-LastVersion.txt`, aka `requirements4pyPhysChem-20241105.txt`, useful to install with `pip` all the Python libraries required by pyPhysChem (``pip install -r requirements4pyPhysChem-LastVersion.txt`)
- new 'getting started with Jupyter-lab'

## **2024.11.05 unreleased version**

### fixed
- in the [tight-binding notebook](TB.ipynb), the deprecated `scipy.integrate.simps` is now replaced with `scipy.integrate.simpson`. Involved to change `simps(y,x)` with `simpson(y,x=x)`

## **2024.10.31 unreleased version**

### changed
- [Molecular representations notebook](./MolecularRepresentations.ipynb):
    - the `jsmol` widget is now replaced with the `py3Dmol` widget
    - a `molView` class has been created to simplify the use of `py3Dmol`
    - the deprecated `AllChem.GetMorganFingerprintAsBitVect`is now replaced with `MorganGenerator`

## **2024.10.01 unreleased version**
### added
- new [Chimie Théorique et Modélisation : modèles simples. Feuilles de calcul Python notebook](./ChimieTheoEtModelisation1-v0.ipynb)

## **2024.07.23 unreleased version**
### added
- new application to RDF profiles in the [`ML-autoencoder` notebook](./ML-Autoencoders.ipynb) (see also [`ML-1DCNN.ipynb` notebook](./ML-1DCNN.ipynb) for a 1D CNN classification of RDF profiles)

## **2024.07.18 unreleased version**
### added
- `QCpy-0(FR)concepts_informatique_quantique.ipynb` preliminary Jupyter Notebook for the "Quantum Computing with python" section
- `QCpy-additionalFiles/illustrations/Bloch_sphere.png` HD Bloch sphere illustration (original by Smite-Meister : CC BY-SA 3.0)
- `QCpy-additionalFiles/illustrations/BlochSphere.png` Lower definition Bloch sphere illustration (original by Smite-Meister : CC BY-SA 3.0)
- `QCpy-additionalFiles/illustrations/circ_paire_bell.png` illustration of a basic quantum circuit for creating bell pairs
- `QCpy-additionalFiles/theoryReminderSheets(FR)/Concepts_cles_mecanique-quantique.pdf` quick course on the basics of quantum mechanics

(author: **Matthieu Charnay**, with **I.C. Gerber**)

## **2024.07.09 unreleased version**
### added
- inpainting of an image added to the [`ML-2DCNN.ipynb`  notebook](./ML-2DCNN.ipynb)

## **2024.07.07 <span style='color:red'>release 1.9.0</span>**
### changed
- [`ML-1DCNN.ipynb` notebook](./ML-1DCNN.ipynb) finalized

## **2024.07.04 unreleased version**
### added
- RDF classification introduced in the [`ML-1DCNN.ipynb` notebook](./ML-1DCNN.ipynb) (RDF profiles created with a in-house `pyNanoMatBuilder` library, still under developmment and not publicly available)
- new variant for the recurrent neural network (RNN) theme: `RNN-RNN_2.ipynb`

## **2024.06.30 unreleased version**
### changed
- previous `ML-1DCNN.ipynb` version renamed as `ML-1DCNN-v0-dev.ipynb` (private version only)

## **2024.06.28 unreleased version**
### added
- `ML-2DCNN.ipynb` updated by **I. C. Gerber**, with the classification of squares/triangles/circles, in relation with the shape of nanoparticles

### changed
- previous `ML-2DCNN.ipynb` version renamed as `ML-2DCNN-v0-dev.ipynb` (private version only)

## **2024.06.19**
### added
- `QCpy-1(FR)-Modele_d-Ising.ipynb` first Jupyter Notebook of the "Quantum Computing with python"
- `QCpy-1(FR)appendix-Modele_d-Ising.ipynb` appendix to this first Jupyter Notebook
- `QCpy-1(FR)correction-Modele_d-Ising.ipynb` correction to this first Jupyter Notebook
- `QCpy-additionalFiles/available_gates.ipynb` list of available quantum gates by default in the myQLM library for python
- `QCpy-additionalFiles/theoryReminderSheets(FR)/Transformation_de_Bogoliubov.pdf` quick course on the Bogoliubov transformation
- `QCpy-additionalFiles/theoryReminderSheets(FR)/Transformation_de_Jordan-Wigner.pdf` quick course on the Jordan-Wigner transformation
- `QCpy-additionalFiles/theoryReminderSheets(FR)/Transformees_de_Fourier_Quantiques.pdf` quick course on different variations of the Quantum Fourier Transform

all notebooks developped by a new co-author, **Matthieu Charnay**, with **I.C. Gerber**

## **2024.06.17**
### changed
- [ML-autoencoder notebook](./ML-Autoencoders.ipynb). MNIST fashion dataset: latent space reduced to 28 instead of 30 (because imgs are 28x28)

## **2024.06.16 <span style='color:red'>release 1.9.0alpha</span>**
### added
- new *Autoencoders applied to SMILES* section in the [ML-autoencoder notebook](./ML-Autoencoders.ipynb) (**co-author**: *Nans Bernard*)
- new *meaning of Morgan fingerprints bits* sub-subsection in `MolecularRepresentations.ipynb`
- `ignoreLargeFiles.sh`, to be run before a `git add --all ` command

## **2024.05.26. unreleased version**
### added
- in-house `pipManagement.py` tool
- last `requirements.txt` files. Such files containing a list of libraries to be installed using pip install, or - even better - using `pipManagement.py`. See also the [pip documentation](https://pip.pypa.io/en/latest/user_guide/#requirements-files) 

### changed
- `ML-1DCNN.ipynb`, `ML-2DCNN.ipynb`, `ML-RNN.ipynb` made available, prior to new updates
- `CHANGE.md` renamed as `ChangeLog.md`, and new structuring with added/changed/fixed subsections

## **2024.02.22. unreleased version**
### added
- discussion about decision boundaries introduced in the [XAI iris4 notebook](./DS4B-Iris4.ipynb)

## **2024.12.02. unreleased version**
### added
- new [Physical Chemistry Problems and Solutions notebook](./PhysChem_ProblemsAndSolutions.ipynb)
  <br>first topic: rotational spectroscopy

## **2024.02.02. unreleased version**
### added
- new explainability topic introduced in a new [iris4 notebook](./DS4B-Iris4.ipynb)

### changed
- TOC changed accordingly

## **2023.12.02. <span style='color:red'>release 1.8.1</span>**
### added
- short exercises and new comments added to the [iris1 notebook](./DS4B-Iris1.ipynb)

### changed
- modification of the [CO2 solubility with ANN notebook](./DS4B-CO2_solubility-ANN.ipynb)
   - one model removed (with full standardization, GC descriptors included)
   - some comments are added to facilitate the self-learning
   - rdkit is now used to display the cations and anions
   - the last part was commented on because of a persistent bug (unimportant part - will be solved later) 

## **2023.12.02. unreleased version** 
### changed
- [Tight binding (TB) notebook](./TB.ipynb) updated with DOS plots (implementation of useful functions to enhance the capabilities of pybinding, including a Monkhorst-Pack mesh to plot DOS)

## **2023.11.28. unreleased version** 
### added
- [development version of an ML-autoencoder notebook (so far, very close to be a copy/paste of one of Aurelien Géron's tutorials)](./ML-Autoencoders.ipynb)

## **2023.11.22. <span style='color:red'>release 1.8.0</span>** 
### changed
- [NMR notebook finalized under the form of a student project](./NMR.ipynb)

## **2023.11.15. Unreleased version**

### changed
- [Tight binding (TB) notebook](./TB.ipynb) completed with graphene

## **2023.11.14. <span style='color:red'>release 1.7.5</span>** 

### changed
- [Tight binding (TB) notebook ](./TB.ipynb) completed with:
    - Peierls distortion of the linear chain of hydrogen atoms
    - 2&times;2 square lattice
    - 2&times;2 rectangular lattice
    - illustrations taken from R. Hoffmann (1991), Solids And Surfaces. A Chemist's View of Bonding in Extended Structures, Wiley-VCH, with &copy; Wiley 1991
 
## **2023.11.13. Unreleased version** 

### added
- new [harmonic oscillator project](Harmonic_Oscillator.ipynb), by **Th. Leininger**, @LCPQ (CNRS-UT3 lab)

## **2023.11.12. <span style='color:red'>release 1.7.4</span>** 

### added
- **new contributor**: I. C. Gerber, @LPCNO (CNRS-UT3-INSA lab)
- new [Tight binding (TB) theme ](./TB.ipynb), adapted from **IC Gerber**'s notebook on this topic
- ML notebooks dev versions still under heavy development and not made available
- [Basics of Artificial Neural Networks (ANNs) for supervised learning notebook](./DS4B-BasicsOfANN.ipynb) is now richly commented, and adapted to self-learning and talktorial format

### changed
- TOC updated

## **2023.11.08. <span style='color:red'>release 1.7.3</span>** 
- new 1.7.3 version released after a careful check that new pyPhysChem rebranding did not introduce major bugs

### added
- [ML-CNN-dev.ipynb notebook renamed as ML-1DCNN-dev.ipynb](ML-1DCNN-dev.ipynb). dev version not uploaded
- new [2D Convolutional Neural Network notebook](ML-2DCNN-dev.ipynb). dev version not uploaded
- new [Autoencoders notebook](ML-Autoencoders-dev). dev version not uploaded
- new [AdvancedPython notebook](AdvancedPython.ipynb). First topic: reshaping NumPy arrays

### changed
- TOC updated
- new BrainHalfHalf style added to the css file

## **2023.10.29. Unreleased version** 

### changed
- project renamed "pyPhysChem" instead of "pytChem"

## **2023.10.26. Unreleased version** 

### added
- new [Convolutional Neural Network notebook](ML-CNN-dev.ipynb). dev version not uploaded
- new [Neural Network notebook: combining regression and classification with Keras](ML-CombineRegressionAndClassification-dev.ipynb). dev version not uploaded

## **2023.10.12. Unreleased version** 

### added
- new [Recurrent Neural Network notebook](ML-RNN-dev.ipynb). dev version not uploaded

## **2023.10.05. <span style='color:red'>release 1.7.1</span>** 

### added
- **new contributor**: F. Jolibois, @LPCNO (CNRS-UT3-INSA lab)
- new [Velocity Verlet project](MD_VVERLET_Student.ipynb) (**author: *Franck Jolibois***)

## **2023.09.29. <span style='color:red'>release 1.7.0</span>** [10.5281/zenodo.8396813](https://doi.org/10.5281/zenodo.8396813)

### changed
- "talktorial" transformation of the ML part
    - pdf support splitted into a couple of pdf files
    - some slides are inserted in notebooks as jpeg images
    - MLChem.pdf updated with new cited studies
- copy of part of the [DS4B-appendix.ipynb](./DS4B-appendix.ipynb) as [DS4B-BasicsOfANN.ipynb](./DS4B-BasicsOfANN.ipynb)

## **2023.09.16. Unreleased version**

### added
- new [python-Computer Algebra System, pCAS, in a nutshell notebook](./pCAS.ipynb)

### changed
- H atom notebook converted into a [Schrödinger model of the Hydrogen atom exercise notebook](HydrogenAtom.ipynb)
 
## **2023.09.01. Unreleased version**

### changed
- [Unsupervised ML applied to the Iris dataset notebook](./DS4B-IrisUML.ipynb) now includes K-means in addition to PCA
- [Molecules notebook renamed MolecularRepresentations.ipynb](./MolecularRepresentations.ipynb)
    - better contextualization of the scripts
    - similarities calculated and plotted
    - fingerprint plots
    - selection of molecules that match a pattern

## **2023.06.22. <span style='color:red'>v1.6.1</span>** [10.5281/zenodo.8069824](https://doi.org/10.5281/zenodo.8069824)

### fixes
- various bug fix

## **2023.05.22. <span style='color:red'>v1.6.0**

### added
- new [Easter Egg notebook](./EasterEgg.ipynb)

### changed
- "Iris3" = [Régression logistique](./DS4B-Iris3.ipynb) is now also available in English (*Supervised Machine Learning applied to classification*)
- "Iris1" Exercise and Solution to exercise is now available in English

## **2023.05.20. <span style='color:red'>v1.5.9</span>**

### changed
- "Iris1" = [Lecture et analyse de la base de données par la librairie pandas](./Exercices-DS4B/DS4B-Iris1-Exercice.ipynb) is now also available in English (*Reading and analyzis of the "iris" database with the pandas library*)
- [Iris1](./DS4B-Iris1.ipynb):
    - default value for `corr()` changed in Pandas version 2.0.0: The default value of `numeric_only` is now `False` => script changed with `dfi.corr(numeric_only=True)`
- "Iris2" = [Statistiques et régression](./DS4B-Iris2.ipynb) is now also available in English (*Statistics and regression*)

## **2023.05.18. Unreleased version**

### added
- new contributor: S. Christodoulou, @LPCNO (CNRS-UT3-INSA lab)
- New [Molecules notebook](./Molecules.ipynb) (in English), mainly based on the ```RDKit``` library and on the ```jupyter_jsmol``` extension
- New [ML-SVR notebook](./DS4B-CO2_solubility-SVR.ipynb) (in English): Prediction of the solubility of CO<sub>2</sub> in ionic liquids with the Support Vector Regression (SVR) method. Illustration of an optimal hyperparameters search (**author: *Stella Christodoulou***)
- New [ML-SVR exercise](./DS4B-Exercices/DS4B-CO2_solubility-SVR-Exercise.ipynb), with the [solution](/DS4B-Exercices/DS4B-CO2_solubility-SVR-ExerciseWithAnswer.ipynb) (**author: *Stella Christodoulou***)

### changed
- The need for the [rdkit](https://www.rdkit.org/) and [jupyter-jsmol](https://pypi.org/project/jupyter-jsmol/) libraries is now indicated in the README.md document

## **2023.01.25. <span style='color:red'>v1.5.0beta2</span>**

### changed
- Install instructions more detailed in [README.md](./README.md) 

## **2023.01.24. <span style='color:red'>v1.5.0beta</span>**

### changed
- ["Python in the Physical Chemistry Lab (PPCL) in a nutshell"](./PPCL.ipynb) project completed, prior to a peer review

## **2023.01.16. <span style='color:red'>v1.5.0alpha</span>**

### added
- New [*Python in the Physical Chemistry Lab (PPCL) in a nutshell* notebook](./PPCL.ipynb) (in English)
- New or modified css classes (ex, app, rq - formerly warn), intro -formerly rq)

## **2022.12.11. Unreleased version**

### added
- New "Puits de potentiel infiniment profond" project (in French, aka "Particle in a box" project)

## **2022.11.29. <span style='color:red'>v1.4.0alpha</span>**

### added
- New release with a decent NMR notebook (although work is still in progress) and of the associated White Paper

### changed
- TOC updated (the Huckel.ipynb and InfiniteSquareWell.ipynb are not yet mentioned)

## **2022.11.27. not released**

### added
- New [*2nd-order NMR* notebook](./NMR.ipynb) (work in progress)

## **2022.11.26. not released**

### added
- New [*Infinite Square Well* notebook](./InfiniteSquareWell.ipynb) (work in progress)
- New [*Huckel* notebook](./Huckel.ipynb) (work in progress)

## **2022.11.06. v1.3.0alpha3**

### added
- New [*Hydrogen atom* notebook](./HydrogenAtom.ipynb) (work in progress)
 
## **2022.11.05. <span style='color:red'>v1.3.0alpha2</span>**

### added
- New [*Equations différentielles* notebook](./DeriveesIntegrales2.ipynb)
    - Requires [sympy module](https://www.sympy.org/en/index.html),as already needed for the [*Dérivées et Intégrales* notebook](./DeriveesIntegrales1.ipynb)
    - Version 0. Strong improvements are needed as well as the implementation of numerical solution of ODE

## **2022.11.02. <span style='color:red'>v1.3.0alpha</span></span>**

### added
- New [*Constantes Physiques et Mathématiques* notebook](./Constantes.ipynb)
- New [*Dérivées et Intégrales* notebook](./DeriveesIntegrales1.ipynb)
    - Requires sympy module
    - Version 0. Strong improvements are needed

### changed
- Reorganization of the folder(s) and file renaming (`DS4B*` prefix added to all *Data Science for Beginners* files and folders)
- Exercises and solution to exercises of the *Data Science for Beginners* topic entirely rewritten:
    - "Iris1" = [Lecture et analyse de la base de données par la librairie pandas](./Exercices-DS4B/DS4B-Iris1-Exercice.ipynb)
    - "Iris2" = [Statistiques et régression](./Exercices-DS4B/DS4B-Iris2-Exercice.ipynb)
    - "Iris3" = [Apprentissage supervisé (supervised Machine Learning) appliqué à la classification (régression logistique)](./Exercices-DS4B/DS4B-Iris3-Exercice.ipynb)

## **2022.08.19. <span style='color:red'>v1.2.1</span>**

### changed
- Comments added to the [PCA notebook](./DataSc4Beginners-IrisPCA.ipynb)

## **2022.06.27. <span style='color:red'>v1.2.0</span>**

### added
- New [Principal Component Analysis (PCA) topic](./DataSc4Beginners-IrisPCA.ipynb)<br>
Minimalistic comments (so far)<br>
Requires modules: keras, tensorflow, scikit-learn, pandas, **plotly**

[&#x1F51D; top &#x1F51D;](#top)
