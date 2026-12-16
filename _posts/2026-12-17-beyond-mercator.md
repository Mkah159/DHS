---
title: "Beyond Mercator: Mapping Russia and the Politics of Geographic Representation"
date: 2026-12-17 00:00:00 +0400
categories: [Assignments]
tags: [GeoNames, cartography, spatial humanities, AI]
---

**By Mohamed Alharbi and Ahmed Alharbi**

## Introduction

During my oral examination, I discussed with Professor Wrisley why Russia appears especially large on Mercator maps. This conversation inspired the research question that Ahmed and I decided to explore together: **How does Web Mercator change the apparent geographical distribution of Russian settlements compared with an equal-area projection, and how can interactive mapping make these differences more visible?**

On September 4, 2026, the UN General Assembly adopted its *Correct the Map* resolution, encouraging more equitable geographic area representations, particularly for Africa ([United Nations 2026a](https://mandates.un.org/mandate/A/RES/80/307)). I initially believed that Russia had opposed the change because Mercator makes the country look larger. However, checking the official meeting transcript showed that Russia voted in favor and recognized the problem of distorted relative areas ([United Nations 2026b](https://transcripts.un.org/en/ga/80/114?t=1717)). This correction showed why verification matters.

Our project uses GeoNames and AI-assisted coding to demonstrate a cartographic mechanism, rather than measure political attitudes.

## Background research and cartographic choices

Mercator is useful for navigation because its spherical form preserves local angles. However, it cannot preserve geographical area simultaneously. For a latitude φ, the spherical Mercator linear scale factor is 1/cos φ, and its local area magnification is therefore 1/cos² φ ([Snyder 1987, 44](https://pubs.usgs.gov/pp/1395/report.pdf#page=56)). At 60°N, the model's local area factor is four; at 75°N, it is approximately 14.93. These factors refer to small patches of the spherical Earth, not the measured surface area of an entire country.

By comparison, Equal Earth was designed to retain relative geographic areas while producing a visually coherent world map ([Šavrič, Patterson, and Jenny 2019](https://doi.org/10.1080/13658816.2018.1504949)). It still alters shapes and angles, demonstrating that an equal-area map is not an undistorted map. The appropriate projection depends on the intended purpose. If the objective is to compare territorial size or the distribution of settlements across latitudes, preserving relative areas is particularly relevant.

After developing the first working version, we compared it with the course's example maps of [Indian toponymic suffixes](https://djwrisley.github.io/DHS/assets/maps/india_toponymic_suffixes.html) and the [UAE topographic lexicon](https://djwrisley.github.io/DHS/assets/maps/uae_topographic_lexicon_swipe_map.html). ChatGPT inspected their source code. India's map has ten toggleable layers, population-based markers, a legend and popups. All layers start visible, and expanded controls may crowd small screens. There is no dedicated place-name search. The UAE map uses a swipe divider to compare water-related and landform-related names, with category filters and detailed popups. Its fixed-width sidebar raises a mobile-layout concern, and although the divider supports mouse and touch events, the inspected code does not implement keyboard operation for it. These are code observations, not completed accessibility tests.

As part of our project, I submitted a common critique prompt to Gemini and Claude, asking them to assess responsiveness, visual clarity, searchability, popups, filtering and accessibility and distinguish evidence from uncertainty. Gemini could retrieve only flattened text for the UAE map and could not access the India map. Claude obtained limited text for both. Both identified the UAE map's useful labels and controls, raised search and keyboard-accessibility concerns, and acknowledged that rendered behavior was not verified. ChatGPT's source inspection provided more specific evidence about category controls, popups, fixed sidebar width and missing divider keyboard handlers. The comparison was valuable because access to a page, source code and runtime behavior are different forms of evidence; agreement among models alone is not validation. A follow-up improvement would be an accessible settlement table as an alternative to interacting with markers.

[Comparison of LLM critiques]({{ '/assets/a4/llm-comparison.md' | relative_url }}).

This retrospective critique reinforced our choice of two visible panels, clear controls, a legend and search; it also exposed the absence of a full settlement-table alternative in our prototype.

## Exploring and filtering GeoNames

We used the Russian country extract from [GeoNames](https://download.geonames.org/export/dump/RU.zip), dated December 16, 2026. The AI-assisted Python exploration parsed the file using the [GeoNames data specification](https://download.geonames.org/export/dump/readme.txt), verified the archive, and counted records by feature class before filtering.

| Data selection | Records |
|---|---:|
| All geographical records in the Russian extract | 413,139 |
| Feature class P (populated places) | 203,266 |
| Class P with zero or missing recorded population | 196,864 |
| Class P with positive recorded population | 6,402 |
| Class P with population ≥ 1,000 | 4,818 |

We accepted a threshold of 1,000 recorded inhabitants to balance coverage and readability. Each selected row preserves its unique GeoNames identifier, name, coordinates, feature code, population, and calculated distortion factor.

The filter also introduced an important limitation. More than 96 percent of the populated-place records in the extract had zero or unrecorded population values. Zero does not establish that a place was uninhabited. Moreover, some class P entries represent subdivisions rather than independent settlements. We therefore count settlement **records**, not towns or actual population density.

Natural Earth's generalized 1:110 million country outlines provide geographical context only ([Natural Earth](https://www.naturalearthdata.com/)). The outlines are contextual and do not endorse territorial claims.

[Download the cleaned dataset]({{ '/assets/a4/russia_settlements_1000plus.csv' | relative_url }}) · [Exploration statistics]({{ '/assets/a4/russia_exploration_summary.json' | relative_url }}) · [Reproducible exploration script]({{ '/assets/a4/explore_russia.py' | relative_url }})

## Interactive map and findings

<div style="margin:1rem 0;">
  <iframe src="{{ '/assets/a4/russia-projection-explorer.html' | relative_url }}" title="Interactive comparison of Web Mercator and Equal Earth for Russian settlements" width="100%" height="1150" loading="lazy" style="border:1px solid #d9e1e0; border-radius:8px;"></iframe>
</div>

[Open the full interactive map in a separate tab]({{ '/assets/a4/russia-projection-explorer.html' | relative_url }})

Both panels display the same selected records through Leaflet. They use the same projected-unit scale, with the same population categories and marker sizes. Both projections have a central meridian of 100°E so that Russia's territory across the antimeridian can be displayed continuously. The right panel implements spherical Equal Earth, while the left uses spherical Web Mercator with shifted longitude. Synchronizing pan and zoom makes direct comparison easier. Population and latitude filters apply to both maps; searching for a settlement reveals its coordinates, recorded population, and estimated local area factor.

![Two synchronized projection maps with 4,818 settlement records]({{ '/assets/a4/figure1-all-settlements.png' | relative_url }})

*Figure 1. The same 4,818 GeoNames records drawn using spherical Mercator and Equal Earth. Marker dimensions remain constant across projections. Source: authors' AI-assisted visualization of GeoNames.*

Records cluster in western Russia and an eastward band through southern Siberia. Between 50°N and 60°N, the subset contains 3,255 records, or 67.6 percent of the total. The projection changes the appearance of that pattern. In the Mercator panel, northern territory occupies considerably more screen space relative to the area-preserving panel. The identical points appear more widely separated in the north because display geometry changes, not counts.

To make the distortion easier to isolate, our map includes four red test polygons representing equal spherical-radius circles of 150 kilometers, centered at 45°, 55°, 65°, and 75°N on the same meridian. On Mercator, the more northerly circles occupy noticeably larger projected areas. On Equal Earth, they preserve comparable areas even though their shapes change.

![The two projections with settlement markers hidden and four geographic test circles]({{ '/assets/a4/figure2-test-circles.png' | relative_url }})

*Figure 2. Our screenshot from Microsoft Edge with settlement markers hidden. The identical geographic-area test circles illustrate how Mercator enlarges northern areas.*

Settlement records illustrate the distortion. The selected dataset has a median local Mercator area factor of 2.97. Moscow's factor is approximately 3.16, Saint Petersburg's is 3.99, and Dikson's is 12.41. These values describe local scale and should not be interpreted as an enlargement factor for each city's administrative area.

![Filtered comparison displaying the seven settlement records at or above 70 degrees north]({{ '/assets/a4/figure3-northern-settlements.png' | relative_url }})

*Figure 3. Our screenshot showing the seven records with reported population of at least 1,000 at or above 70°N. The filter does not represent every populated location in Arctic Russia.*

Both panels show the same seven northern records; Mercator exaggerates their surroundings. The comparison illustrates how maps may influence spatial interpretation without establishing an effect on political opinions.

## Prompting and iterative development

My starting request to ChatGPT connected the oral exam to the assignment:

```text
I wanted to mention that during my oral exam the professor mentioned that if I planned on completing assignment 4 I could use like a mercator map of the un of russia in like google earth since we were talking about mercator maps and kept going in depth so I wanted to know if we could work on that
```

The initial request communicated a topic but not specific data or design. After I accepted the approach and threshold, ChatGPT drafted the following directive (AI-authored and approved in conversation, excerpted here):

```text
Act as a spatial humanities developer and web cartographer. Using the verified RU GeoNames dump, construct a self-contained interactive Leaflet-based visualization comparing Web Mercator and Equal Earth. Use a single, documented set of Russian populated-place records with identical symbol sizes and categories across both maps. Let users filter by recorded population and latitude and select a place to see its name, GeoNames ID, population value, coordinates and approximate spherical Mercator local areal scale factor. Explain that the factor is not a city-area measurement. Keep the map views comparable, handle the antimeridian, include an informative legend and source attribution, and do not suggest any political position that is unsupported by verified evidence.
```

This aligns with the assignment's discussion of Ian Muehlenhaus's *Prompt Cartography*: a cartographer articulates design intent and evaluates the result ([Wrisley 2026](https://djwrisley.github.io/DHS/blog/AI-and-spatial-humanities/)). The AI chose technical details such as projection functions, code structure, and the visual palette. We did not independently author the code.

The first version failed when I opened it in Microsoft Edge. The surrounding interface loaded, but both map panels were empty. I sent a screenshot to ChatGPT and followed its request to inspect the browser console.

![Edge developer console displaying the location declaration syntax error]({{ '/assets/a4/figure4-debugging.png' | relative_url }})

*Figure 4. Initial map failure and console evidence from our testing (cropped to remove the browser address bar).*

```text
Uncaught SyntaxError: Identifier 'location' has already been declared
```

The agent reproduced the failure and determined that a global JavaScript function name conflicted with the browser's existing location property. It renamed the function and placed the application code in its own scope. The revised version added an error message for initialization failures, a settlement visibility toggle, and a smaller initial zoom for narrow screens. I reopened Version 2 and confirmed that the two maps rendered, the settlement layer could be hidden, and the latitude filter returned seven records.

This process reflects Gandhi's recommendation to build geospatial workflows incrementally and validate their outputs rather than trusting the initial result ([Gandhi 2026](https://courses.spatialthoughts.com/agentic-coding-geospatial.html)). [Research and prompt log]({{ '/assets/a4/research-and-prompt-log.md' | relative_url }}). The agent checked matching record counts, projection round-trip accuracy and agreement with a published PROJ forward example. The initial failure demonstrates that a plausible interface does not establish a working map.

## Critical reflection

Kitchin and Lauriault's concept of a data assemblage helps explain why this exercise involves more than a neutral set of points ([Kitchin and Lauriault 2014](https://mural.maynoothuniversity.ie/id/eprint/5683/1/KitchinLauriault_CriticalDataStudies_ProgrammableCity_WorkingPaper2_SSRN-id2474112.pdf)). The resulting map reflects decisions about how places were recorded, which feature classes were selected, what counts as sufficient population, which projections were compared, and how AI interpreted the task. The geographic pattern is therefore shaped by both the database and our analytical choices.

Interactive map design offers opportunities to make those decisions visible, but it introduces trade-offs. For example, the overlapping markers in western Russia demonstrate a limitation of using fixed point symbols at the overview scale. The population filter and zoom controls reduce clutter, while the visibility toggle separates the boundary and distortion experiment from settlement symbols. The map still does not provide a density estimate normalized by surface area or a fully accessible textual alternative for every point. A future improvement could use equal-area aggregation and census or historical settlement data to investigate population density or the evolution of settlement geography more directly.

AI accelerates interactive map creation, but human judgment is necessary to interpret data, select meaningful comparisons, correct claims and test results. The UN discussion gives choices about cartographic scale and visibility a political and cultural context, while GeoNames demonstrates their practical effects.

**AI-use disclosure:** ChatGPT assisted in researching sources, exploring and filtering GeoNames, coding and debugging the visualization, organizing the documented prompt sequence, and drafting this text. Ahmed and I completed the assignment as a pair. I (Mohamed) supplied the oral-exam topic, approved the map direction in the documented conversation, tested the map in Edge, provided screenshots, and shared the additional LLM critiques. The individual experiences in this essay are written from my perspective, while the project and analysis are our joint work. Gemini and Claude supplied additional comparative critiques.

## References

- Gandhi, Ujaval. 2026. [*Agentic Coding for Geospatial*](https://courses.spatialthoughts.com/agentic-coding-geospatial.html). Spatial Thoughts.
- GeoNames. 2026. [Russian Federation country extract](https://download.geonames.org/export/dump/RU.zip), dated December 16, 2026; [data specification](https://download.geonames.org/export/dump/readme.txt). CC BY 4.0.
- Kitchin, Rob, and Tracey P. Lauriault. 2014. [“Towards Critical Data Studies: Charting and Unpacking Data Assemblages and Their Work.”](https://mural.maynoothuniversity.ie/id/eprint/5683/1/KitchinLauriault_CriticalDataStudies_ProgrammableCity_WorkingPaper2_SSRN-id2474112.pdf) *The Programmable City*, Working Paper 2.
- Leaflet. [JavaScript API Reference](https://leafletjs.com/reference.html). Version 1.9.4 used in the map.
- Muehlenhaus, Ian. [*Prompt Cartography: Interactive Web Map Design with LLMs*](https://www.routledge.com/Prompt-Cartography-Interactive-Web-Map-Design-with-LLMs/Muehlenhaus/p/book/9781003797920). Routledge. Chapters 1–2 assigned in the course; discussion in this draft references the assignment's description of the reading.
- Natural Earth. [1:110m Vector Data](https://www.naturalearthdata.com/downloads/110m-cultural-vectors/). Public domain.
- Šavrič, Bojan, Tom Patterson, and Bernhard Jenny. 2019. [“The Equal Earth Map Projection.”](https://doi.org/10.1080/13658816.2018.1504949) *International Journal of Geographical Information Science* 33 (3): 454–465.
- Snyder, John P. 1987. [*Map Projections—A Working Manual*](https://pubs.usgs.gov/pp/1395/report.pdf#page=56). U.S. Geological Survey Professional Paper 1395.
- United Nations. 2026a. [“Correct the Map: Rebalancing Global Cartographic Representation and Promoting Equitable Representation of the World's Regions, Particularly Africa.”](https://mandates.un.org/mandate/A/RES/80/307) General Assembly Resolution A/RES/80/307.
- United Nations. 2026b. [General Assembly, 114th Plenary Meeting, 80th Session: Russian Federation Statement](https://transcripts.un.org/en/ga/80/114?t=1717).
- Wrisley, David J. 2026. [“Assignment 4: Prompt Cartography and Spatial Humanities.”](https://djwrisley.github.io/DHS/blog/AI-and-spatial-humanities/) CDAD-UH 1033.
