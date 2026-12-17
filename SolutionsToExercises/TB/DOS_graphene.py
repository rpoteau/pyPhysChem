# Solution: DOS of graphene at T = 1000 K, full bandwidth and zoom around E_F
from IPython.display import Markdown, display

plot_kdosMP(Gsolver, Glattice, n_electrons=2, temperature=1000, saveFig_path=saveFig_path, FigName="DOS_Graphene")
plot_kdosMP(Gsolver, Glattice, n_electrons=2, temperature=1000, E_window=(-0.5, 0.5), saveFig_path=saveFig_path, FigName="DOS_Graphene_zoom")


display(Markdown("""
**Where does *E*<sub>F</sub> sit, and why?**

With `n_electrons=2` (one π-electron per carbon atom, two atoms per unit
cell), the π system is exactly half-filled. The two π bands of graphene
touch at the Dirac point (K), so the highest occupied and lowest virtual
states coincide there: *E*<sub>F</sub> is found exactly at *E* = 0 eV,
which is also the Dirac point itself. This is consistent with graphene
being a *zero-gap* semiconductor rather than an insulator: there is no
energy range forbidden to electrons, only a single point of vanishing
DOS where the bands meet.

**What happens around *E*<sub>F</sub> on the zoomed plot?**

Right below *E*<sub>F</sub>, the shaded (occupied) region no longer
reaches all the way to the DOS curve: a thin sliver near *E* = 0 is left
unshaded, meaning some valence states right at the top of the band are
only partially occupied. Symmetrically, right above *E*<sub>F</sub>, a
thin shaded sliver appears inside what would be the empty conduction
band at *T* = 0: a few conduction states are thermally populated. The
two slivers have equal area, since the chemical potential *µ*(*T*) is
adjusted so that the total number of electrons stays exactly 2.

This is fully compatible with *g*(*E*) → 0 at the Dirac point: there
*are* electrons promoted across *E*<sub>F</sub>, but very few, because
there are very few states available to promote them into or out of in
the first place (the DOS itself is small there, vanishing linearly,
*g*(*E*) ∝ |*E*|, for the 2D Dirac dispersion). A metal, with a large
DOS right at *E*<sub>F</sub>, would show a much more pronounced effect
at the same temperature.

**Why is the effect only visible when zoomed in?**

Two reasons combine:
* *Energy scale.* The thermal smearing of the Fermi-Dirac distribution
  extends over a few *k*<sub>B</sub>*T* around *E*<sub>F</sub>; at
  1000 K, *k*<sub>B</sub>*T* ≈ 0.086 eV, to be compared with the full
  π-bandwidth, ±3|*t*| ≈ ±8.4 eV. The effect is confined to a window
  about 100 times narrower than the one shown on the full-bandwidth
  plot, and is simply invisible at that scale.
* *Vanishing DOS.* Even within that narrow window, the number of
  states being redistributed is small, because *g*(*E*) itself is
  small near the Dirac point — unlike, say, the van Hove singularities
  of the Peierls-distorted H<sub>2</sub> chain, where the same
  *k*<sub>B</sub>*T* redistributes a much larger DOS and produces a
  visibly bigger effect at a comparable temperature.

So there is no inconsistency: the two plots are two views of the same,
physically small but real, thermal excitation of carriers across
graphene's vanishing gap.
"""))
