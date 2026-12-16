Paper versions
==============

v0  main_v0.pdf  First full model draft; fit results not final.
                 Built from commit 3659fd6; frozen 2026-11-25.

v1  main_v1.pdf  As v0, with the fit results made final.
                 Built from commit 8eecf56 (code tag manuscript-v1); frozen 2026-12-02.
                 Caveat: two rows of the best-fit table, NGC247SS 0.3-10 keV BH4a
                 and NGC5408 BH2, are fits made before the C36 transfer table;
                 under the current table their refits give chi2 302 and 2.23;
                 v2 replaces these fits with the v2 refit round.
                 Source: versions/main_v1.tex is main.tex with its sections
                 written in (latexpand), saved 2026-12-16; it builds from the
                 repository root and needs figures/ and refs.bib. It differs
                 from main_v1.pdf only in the SS 433 envelope example of
                 App. A4, corrected on 3 Dec (shown in blue).
                 Git tag paper-v1 marks the full state (figures included).

v2  (main_v2.tex, not yet frozen)
                 Limited number of model presets.
                 Correction to the fitting: only the P07* Mdot profile is kept:
                 f_in tied to eps_w at the actual inner radius
                 (mdot0* = 6 mdot0 r_g/r_in); presets BH1s, BH4s, NS6s, NS7s.
                 NS models separated into with-wind and without-wind versions.
                 Stage-2 transfer table with interpolations by a function that is
                 continuous and has a continuous first derivative.
                 omega >= 0.20 for the presets with free omega.
                 Monte Carlo checks for a moving wind (appendix).
                 Status: fit tables and figures carry the v2 refit round
                 (P07* presets; 15 best fits, one per source and band);
                 the Monte Carlo checks of these 15 fits are done; both
                 M81ULS fits fail them.
                 Changes since v1 are shown in blue.
                 
v3  (planned)   added variable funnels for NS presets

v4  (planned, not started)
                 v2 plus the moving-wind (stage-1) correction of the wind
                 photosphere in the model; absorption in the wind reported as a
                 diagnostic class per fit (not in the fit likelihood).

v5  (planned, not started)
                 v3 plus the moving-wind (stage-1) correction of the wind
                 photosphere in the model; absorption in the wind reported as a
                 diagnostic class per fit (not in the fit likelihood).

The PDFs in this folder are frozen and are not rebuilt.
