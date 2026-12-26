# Fact check: significant-volcanic-eruptions

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks in `archive/volcanoes.json` (field deathsTotal): Tambora 1815 60,000; Krakatau 1883 36,417; Ilopango 450 30,000; Pelee 1902 28,000; Ruiz 1985 23,080; sum for year >= 1950 is 38,435 over 206 eruptions (`eruption` true), plus 3,462 over 48 events that were not eruptions; since 2000: Mayon 2006 1,266, Krakatau 2018 437, Merapi 2010 367; by country, Indonesia sums to 143,502 (next El Salvador 30,327). 903 items in all.

Claims not in the data: causes of death narratives (Tambora famine and disease, Krakatau tsunamis, Armero mudflow, Mayon typhoon) are from NCEI event comments and standard accounts; the licence (17 U.S.C. 105); the NCEI citation (NCEI dataset page).
