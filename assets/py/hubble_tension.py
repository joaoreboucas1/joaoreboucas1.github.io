import os
import matplotlib.pyplot as plt

# H0 measurements in km/s/Mpc, assuming flat LCDM for the CMB.
# Each entry: (arXiv submission date as year + month, H0, lower error, upper error)
# Points are placed at the arXiv v1 submission month so results from the same year do not overlap.
def date(year, month):
    return year + (month - 0.5)/12

# Distance ladder: Cepheids + SNe Ia
ladder = [
    (date(2005, 3),  73.0,  6.4,  6.4),   # Riess+2005, astro-ph/0503159: 73 ± 4 (stat) ± 5 (sys), added in quadrature
    (date(2009, 5),  74.2,  3.6,  3.6),   # Riess+2009 (SH0ES), arXiv:0905.0695
    (date(2011, 3),  73.8,  2.4,  2.4),   # Riess+2011, arXiv:1103.2976
    (date(2016, 4),  73.24, 1.74, 1.74),  # Riess+2016, arXiv:1604.01424
    (date(2018, 1),  73.48, 1.66, 1.66),  # Riess+2018, arXiv:1801.01120 (HST spatial-scan MW parallaxes)
    (date(2019, 3),  74.03, 1.42, 1.42),  # Riess+2019, arXiv:1903.07603 (LMC detached eclipsing binaries)
    (date(2020, 12), 73.2,  1.3,  1.3),   # Riess+2021, arXiv:2012.08534 (Gaia EDR3)
    (date(2021, 12), 73.04, 1.04, 1.04),  # Riess+2022, arXiv:2112.04510 (baseline Cepheid-SN sample)
    (date(2023, 5),  73.29, 0.90, 0.90),  # Murakami+2023, arXiv:2306.00070
    (date(2024, 4),  73.17, 0.86, 0.86),  # Breuval+2024, arXiv:2404.08038 (SMC as fourth anchor)
]
h0dn = [
    (date(2025, 10), 73.50, 0.81, 0.81),  # H0DN Collaboration 2025, arXiv:2510.23823 (baseline)
]

# CMB
wmap = [
    (date(2003, 2),  72.0,  5.0,  5.0),   # Spergel+2003, WMAP1, astro-ph/0302209 (WMAP only)
    (date(2006, 3),  73.2,  3.2,  3.1),   # Spergel+2007, WMAP3, astro-ph/0603449 (WMAP only)
    (date(2008, 3),  71.9,  2.7,  2.6),   # Dunkley+2009, WMAP5, arXiv:0803.0586 (WMAP only, Table 2)
    (date(2010, 1),  71.0,  2.5,  2.5),   # Larson+2011, WMAP7, arXiv:1001.4635 (WMAP only, Table 3)
    (date(2012, 12), 70.0,  2.2,  2.2),   # Hinshaw+2013, WMAP9, arXiv:1212.5226 (WMAP only, Table 4)
]
planck = [
    (date(2013, 3),  67.3,  1.2,  1.2),   # Planck 2013 XVI, arXiv:1303.5076 (Planck+WP)
    (date(2015, 2),  67.51, 0.64, 0.64),  # Planck 2015 XIII, arXiv:1502.01589 (TT,TE,EE+lowP+lensing)
    (date(2018, 7),  67.36, 0.54, 0.54),  # Planck 2018 VI, arXiv:1807.06209 (TT,TE,EE+lowE+lensing)
]
spt = [
    (date(2017, 7),  71.3,  2.1,  2.1),   # Henning+2018, SPTpol TE/EE, arXiv:1707.09353
    (date(2021, 1),  68.8,  1.5,  1.5),   # Dutcher+2021, SPT-3G 2018 TE/EE, arXiv:2101.01684
    (date(2022, 12), 68.3,  1.5,  1.5),   # Balkenhol+2023, SPT-3G 2018 TT/TE/EE, arXiv:2212.05642
    (date(2025, 6),  66.66, 0.60, 0.60),  # Camphuis+2025, SPT-3G D1, arXiv:2506.20707
]
act = [
    (date(2020, 7),  67.9,  1.5,  1.5),   # Aiola+2020, ACT DR4 alone, arXiv:2007.07288
    (date(2025, 3),  66.11, 0.79, 0.79),  # Louis+2025, ACT DR6 alone (+ Planck Sroll2 tau), arXiv:2503.14452, Table 5
]
combined = [
    (date(2025, 8),  67.19, 0.38, 0.38),  # Camphuis+2025, CMB-SPA (SPT-3G D1 + Planck + ACT DR6), arXiv:2506.20707
                                          # placed two months after SPT-3G D1 so the points do not overlap
]

# Style matching the website, with LaTeX fonts
bg, text = "#d1cebb", "#171d20"
plt.rcParams.update({
    "text.usetex": True, "font.family": "serif", "font.size": 13,
    "text.color": text, "axes.labelcolor": text,
    "xtick.color": text, "ytick.color": text, "axes.edgecolor": text,
})

fig, ax = plt.subplots(figsize=(9, 5.5), facecolor=bg)
ax.set_facecolor(bg)

# Bands for the most recent local and CMB results
_, h_loc, s_loc, _ = h0dn[-1]
_, h_cmb, s_cmb, _ = combined[-1]
ax.axhspan(h_loc - s_loc, h_loc + s_loc, color="#e8491d", alpha=0.15, lw=0)
ax.axhspan(h_cmb - s_cmb, h_cmb + s_cmb, color=text, alpha=0.12, lw=0)

def plot(data, color, marker, label, size=6):
    ax.errorbar([d[0] for d in data], [d[1] for d in data],
                yerr=[[d[2] for d in data], [d[3] for d in data]],
                fmt=marker, color=color, ms=size, capsize=3, lw=1.5, label=label)

plot(ladder,   "#e8491d", "o", "SH0ES")
plot(h0dn,     "#a3270a", "p", "H0DN", size=9)
plot(wmap,     "#8a6d9e", "v", "WMAP")
plot(planck,   "#35424a", "s", "Planck")
plot(spt,      "#4a7fa8", "D", "SPT")
plot(act,      "#6a7f1f", "^", "ACT")
plot(combined, text,      "*", "SPT+Planck+ACT", size=12)

# Label the bands where they do not overlap data points
ax.text(2027.4, h_loc + s_loc + 0.2, "H0DN 2025", ha="right", va="bottom", color="#a3270a")
ax.text(2007.5, h_cmb - s_cmb - 0.2, "CMB-SPA 2025", ha="center", va="top", color=text)

ax.set_xlabel("Year")
ax.set_ylabel(r"$H_0\ [\mathrm{km\,s^{-1}\,Mpc^{-1}}]$")
ax.set_xlim(2002, 2027.5)
ax.set_xticks(range(2003, 2027, 3))
ax.set_ylim(60, 81)
ax.set_yticks(range(60, 81, 4))
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
ax.legend(frameon=False, loc="lower left", ncol=4, fontsize=11)

fig.tight_layout()
here = os.path.dirname(os.path.abspath(__file__))
fig.savefig(os.path.join(here, "../images/hubble_tension.png"), dpi=200, facecolor=bg)
