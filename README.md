Tambora's eruption in 1815 killed about 60,000 people, more than all the eruptions since 1950 put together (about 38,000). This dataset is NOAA's database of about 900 significant volcanic eruptions and other volcanic events from 4360 BC to 2026: those that killed people, caused moderate damage, reached explosivity 6 or more, or set off a tsunami or earthquake. Each has its date, volcano, country, location, explosivity, and the deaths, injuries, missing, houses destroyed and damage where known.

## What stands out

- **A few eruptions account for most deaths.** Tambora (1815, about 60,000 including the famine and disease that followed), Krakatau (1883, about 36,000, mostly from its tsunamis), Ilopango (about AD 450, 30,000), Mont Pelée (1902, 28,000) and Nevado del Ruiz (1985, 23,000, from a mudflow that buried Armero) are the five deadliest.
- **Since 1950, eruptions have killed about 38,000 people.** Just over 200 eruptions killed someone; more than half the total is Nevado del Ruiz alone. Nearly 50 other events at volcanoes with no eruption, such as gas leaks and mudflows, killed about 3,500 more, most of them in Nicaragua in 1998 (San Cristóbal, a mudflow) and Indonesia in 1979 (Iliwerung, a tsunami). Since 2000 the deadliest were Mayon (2006, about 1,300, from mudflows after a typhoon), Anak Krakatau's 2018 tsunami (437) and Merapi (2010, 367).
- **Indonesia has the most deaths,** about 144,000 across all its significant events including the tsunamis they caused, nearly five times any other country.

## Data

`data/eruptions.csv`: one row per event (about 900), with date (year, and month and day where known; negative years are BC), volcano, country and location, coordinates and elevation, volcano type, explosivity (VEI), whether it was an eruption (about 75 events were not: filter on `eruption` to leave them out), what killed people (NOAA's codes: pyroclastic flows, ash, mudflows, tsunamis and so on), deaths, injuries, missing, houses destroyed and damage, both for the eruption itself and in total (adding the tsunamis and earthquakes it caused), NOAA's order-of-magnitude scales for total deaths and damage, and links to NOAA's tsunami and earthquake events and the Smithsonian volcano number.

## Caveats

- **Old death tolls are estimates,** and some are disputed; NOAA's order-of-magnitude columns give the size where no number is reliable.
- **Significant, not all.** Only eruptions meeting NOAA's criteria are included; the Smithsonian's catalogue of all eruptions is much longer.
- **Total includes knock-on effects.** `deaths_total` adds deaths from tsunamis and earthquakes caused by the eruption, and NOAA counts some indirect deaths (famine, disease) too, as for Tambora.
- **Damage is in dollars of the time,** not adjusted for inflation, and given for few events.

## Source and licence

NOAA National Centers for Environmental Information (NCEI), [Global Significant Volcanic Eruptions Database](https://www.ngdc.noaa.gov/hazel/view/hazards/volcano/event-search) (doi:10.7289/V5JW8BSH), from the NCEI hazard service API, retrieved 18 December 2026; the API response is archived in `archive/`.

Public domain. The database is a work of the US federal government, which has no copyright under [17 U.S.C. 105](https://www.law.cornell.edu/uscode/text/17/105). Cite as: National Geophysical Data Center / World Data Service (NGDC/WDS): NCEI/WDS Global Significant Volcanic Eruptions Database. NOAA National Centers for Environmental Information. doi:10.7289/V5JW8BSH.

Changes made here: the API's records flattened into one CSV with plain column names and stray spaces trimmed from a few codes; NOAA's other scale columns (injuries, missing, houses, eruption-only deaths) and its timing code are left out.

## Upkeep

Living, updated monthly. NCEI adds significant eruptions as they happen and revises older records; a GitHub Action (`.github/workflows/update.yml`) runs on the 9th of each month, re-downloads the database, rebuilds `data/`, runs the data gate and commits, and opens an issue so the figures quoted here and in the chart are updated.
