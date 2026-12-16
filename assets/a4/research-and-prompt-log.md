# Assignment 4 — Beyond Mercator
## Research question
How does Web Mercator alter the apparent geography of Russian settlements compared with an equal-area projection, and how can interactive cartography make these effects legible?

## Context and evidence
The project follows a discussion of Mercator distortion in the oral exam. The UN General Assembly adopted its Correct the Map resolution on 4 September 2026. Russia voted in favour; this project does not attribute opposition to Russia. The resolution encourages equal-area maps when relative geographic size matters rather than prohibiting Mercator.

Sources:
- [Assignment instructions — Professor David Wrisley](https://djwrisley.github.io/DHS/blog/AI-and-spatial-humanities/)
- [UN: Correct the Map, A/RES/80/307](https://mandates.un.org/mandate/A/RES/80/307)
- [UN: Official plenary meeting transcript, Russian Federation statement](https://transcripts.un.org/en/ga/80/114?t=1717)
- [John P. Snyder, USGS, Map Projections—A Working Manual, p. 44](https://pubs.usgs.gov/pp/1395/report.pdf#page=56)
- [Šavrič, Patterson & Jenny (2019), The Equal Earth map projection, IJGIS, 33(3), 454–465](https://doi.org/10.1080/13658816.2018.1504949)
- [GeoNames country extract RU.zip](https://download.geonames.org/export/dump/RU.zip) and [data specification](https://download.geonames.org/export/dump/readme.txt), CC BY 4.0.
- [Leaflet documentation](https://leafletjs.com/reference.html)
- [Muehlenhaus, Prompt Cartography: Interactive Web Map Design with LLMs](https://www.routledge.com/Prompt-Cartography-Interactive-Web-Map-Design-with-LLMs/Muehlenhaus/p/book/9781003797920), chapters 1–2 are assigned readings. Publisher description checked; chapters still to be read.
- [Ujaval Gandhi, Agentic Coding for Geospatial](https://courses.spatialthoughts.com/agentic-coding-geospatial.html), especially human validation and established geospatial methods.

## Data strategy (initial proposal)
Explore the entire RU GeoNames dump before filtering. Compare GeoNames feature class P (populated places) with a readable working subset of records reporting at least 1,000 inhabitants. Zero or unrecorded population is not assumed to mean an uninhabited location. The recommended 1,000-person threshold was chosen in consultation with the student. GeoNames is a gazetteer, not a complete census; the count of records cannot be treated as population density.

Compute approximate local areal magnification for spherical Mercator as sec²(latitude). This describes the projected area of an infinitesimal geographic patch relative to its spherical surface area, not the area of a city or the factor by which Russia as a whole is enlarged. Equal Earth preserves relative areas but does not preserve all shapes. Both projections should display precisely the same settlement records.

## Prompt history — actual conversation
1. Student supplied assignment link and requested help completing the bonus assignment.
2. Student referred to the oral examination conversation about Mercator maps, Russia and Google Earth.
3. Student described their recollection that Russia opposed the UN changing its map. The AI researched official UN records and corrected the factual claim.
4. Student agreed to proceed with this topic: “ok lets begin”.
5. AI began downloading the GeoNames dataset and proposed a reproducible exploration and map design.
6. A threshold of 1,000 recorded inhabitants was selected for the main map. The student delegated the choice after being offered three options.

## Verified first exploration
Source archive: Russia country dump, retrieved 17 December 2026 UAE time; archive server last-modified date 16 December 2026. ZIP CRC validation passed. All lines had the specified 19 fields. Selected GeoNames identifiers are unique.

| Metric | Count or value |
|---|---:|
| Total GeoNames records in RU dump | 413,139 |
| Class P populated-place records | 203,266 |
| Class P records with zero or unrecorded population | 196,864 |
| Class P records with positive population | 6,402 |
| Class P records with population ≥ 1,000 | 4,818 |
| Selected latitude range | 41.42245–73.50819°N |
| Median local spherical Mercator areal factor | 2.966× |
| Highest selected local factor (Dikson) | 12.409× |

3,255 of 4,818 selected records (67.6%) fall between 50° and 60° north. This is a distribution of selected GeoNames records, not actual population density, nor evidence on its own that a map projection changes public opinion.

Illustrative same-record comparisons:
- Moscow: 55.75204°N, approximately 3.157×.
- Saint Petersburg: 59.93863°N, approximately 3.985×.
- Dikson: 73.50819°N, approximately 12.409×.

The large number of unrecorded/zero population fields makes filtering a substantial limitation. The map should state this explicitly.

## Proposed next directive prompt (not yet submitted as a student prompt)
Act as a spatial humanities developer and web cartographer. Using the verified RU GeoNames dump, construct a self-contained interactive Leaflet-based visualization comparing Web Mercator and Equal Earth. Use a single, documented set of Russian populated-place records with identical symbol sizes and categories across both maps. Let users filter by recorded population and latitude and select a place to see its name, GeoNames ID, population value, coordinates and approximate spherical Mercator local areal scale factor. Explain that the factor is not a city-area measurement. Keep the map views comparable, handle the antimeridian, include an informative legend and source attribution, and do not suggest any political position that is unsupported by verified evidence. Keep any base-map boundaries as contextual geography only and distinguish contested boundaries from GeoNames country classification. Prioritize readable desktop and mobile layouts, accessibility, and uncertainty disclosure.

## Remaining work
- Discuss the limitations and implications of the chosen settlement filter.
- Read assigned chapters and course material; compare the example maps with a second LLM and keep both critiques.
- Analyze verified data and create the first map.
- Test and revise based on actual observed problems: screenshots, prompt refinements, checks.
- Write 1,500–2,000 words on the GitHub Pages course site; include map(s), screenshots, sources, and honest process reflection.
- Confirm permission for any late submission: the published assignment deadline was 16 December 2026 at 5 p.m.

## Map version 1 — implemented
The student agreed to proceed ("ok") after discussing the map-building stage. The assistant-directed implementation followed the previously proposed directive prompt, rather than a verbatim prompt independently entered by the student. The prompt record therefore distinguishes the student's approval from AI-authored design choices.

Implemented in `Russia_Projection_Explorer_v1.html`: a self-contained Leaflet 1.9.4 map with a pair of synchronized maps using spherical Mercator and spherical Equal Earth, 100°E central meridian, and matched projected-metres-per-pixel zoom scales. Both maps use the same 4,818 records, identical population-based marker symbology, filters, search, linked selection and 150 km spherical-radius test polygons at 45°, 55°, 65° and 75°N. The circles demonstrate local area distortion independently of point-marker size. The world outlines come from [Natural Earth 1:110m country boundaries](https://www.naturalearthdata.com/) solely as generalized geographic context; they do not add analytical variables. The map has source attribution and a boundaries disclaimer.

Actual checks: JavaScript syntax validated; 4,818 unique record IDs; seven records north of 70°N; 214 records with population ≥ 100,000; maximum local factor 12.409×. All selected-point latitudes round-tripped through Equal Earth to within 5×10⁻¹⁴ degrees. A test coordinate (122°, 47°) matched the spherical [PROJ Equal Earth example](https://proj4.org/en/stable/operations/projections/eqearth.html) to its displayed precision. The local browser executable was unavailable, and the attempted browser installation was blocked; no interactive visual inspection or screenshot is claimed. The student should open the HTML in Chrome/Edge, assess the visual comparison and test zoom, search, filters and reset. Record actual issues and refine the map in a subsequent prompt.

Next refinement prompt should be based on observed evidence, particularly visual clutter, mobile layout, panning/zoom synchronization, and whether the test-circle labels and projection differences are immediately clear.

## Map version 2 — user-observed failure and revision
**Observed evidence:** The student opened Version 1 in Microsoft Edge and provided a screenshot showing the complete interface but two empty map panels. The student's DevTools console screenshot confirmed: `Uncaught SyntaxError: Identifier 'location' has already been declared` (line 685). A separately acquired headless Chromium runtime reproduced the same exception. The global function `location(r)` collided with the browser's built-in window.location property, preventing the entire application script from running.

**Actual correction:** The assistant isolated the application code in a function scope and renamed the function `settlementCoordinates(r)`. An error handler now displays initialization errors instead of silently leaving empty panels. The assistant also added an independent settlement visibility toggle (making the Russia outline and test circles easier to see) and a smaller initial zoom on narrow screens. These design choices were made by the assistant based on the visible failure and the comparison's analytical purpose, not presented as independent student prompts.

**Verification:** Version 2 was rendered in Chromium. Both panels rendered the same 4,818 records; switching population threshold to 100,000 yielded 214; the latitude filter for 70°N and above yielded seven; searching Moscow and Dikson displayed settlement details, including Dikson's 12.41× factor; Reset restored all 4,818 records; mobile-width layout showed no horizontal overflow. No page errors occurred during these tests. A full desktop rendering was saved as `Russia_Projection_Explorer_v2.png`. The student should confirm the corrected HTML works in their own Edge browser.

## Student verification and comparison with other LLMs
The student supplied three actual Version 2 screenshots in Edge: 4,818 records selected, markers hidden with test circles visible, and seven records selected by the 70°N-and-above filter. The student also submitted the shared sample-map critique prompt to Gemini and Claude and pasted both responses. See llm-comparison.md for the actual prompt, a comparative summary, and access limitations. ChatGPT retrieved and inspected the HTML/CSS/JS of both instructor examples after the first working map was already created, so this comparison is a retrospective evaluation, not a claim that those critiques originally caused the design choices.

## Authorship clarification
Mohamed clarified that Ahmed Alharbi, his brother, is a co-author of this assignment. The joint authorship is credited on the essay and final map. The prompt log preserves the actual recorded conversation and individually verified activities; it does not attribute undocumented tasks to Ahmed. Both students should publish the joint work on their own course sites.
