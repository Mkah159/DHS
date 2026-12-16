# Comparison of LLM critiques (17 December 2026)

The student submitted the following shared prompt to Gemini and Claude and returned both responses during the ChatGPT conversation:

> Critique Professor Wrisley’s sample interactive maps https://djwrisley.github.io/DHS/assets/maps/india_toponymic_suffixes.html and https://djwrisley.github.io/DHS/assets/maps/uae_topographic_lexicon_swipe_map.html for responsiveness, visual clarity, searchability, popups, filtering and accessibility. Identify what you can actually verify and what you cannot.

| Criterion | Gemini | Claude | ChatGPT direct source inspection |
|---|---|---|---|
| Access | UAE text only; India inaccessible | Partial text for each | HTML, CSS and JavaScript for both; did not execute sample maps for critique |
| Visual clarity | Praised UAE heading, counts and pane labels; styling not verified | Praised direct pane labels and count feedback; visual appearance unverified | India uses ten visible-by-default layers, canvas markers, two expanded controls; UAE has labels, category groups and counts |
| Search | No UAE search input in extract; dynamic insertion not ruled out | No search box found in either text extraction; JS caveat | No dedicated name search in inspected example code |
| Popups | Cannot verify | Cannot verify | India: name, code, linguistic strand and population; UAE: name, ASCII, lexicon, emirate, feature code, elevation and coordinates |
| Filtering | UAE Show All and Center Divider visible; behavior unknown | Counts and controls visible; interaction unknown | India layer groups and toggles; UAE category checkbox logic and divider-clipping functions present |
| Responsiveness/accessibility | Potential narrow-screen crowding and inaccessible divider; suggested keyboard and slider semantics | Potential drag-handle and small-touch-target issues; suggested searchable table | UAE sidebar fixed at 340px, code supports mouse and touch, but no keyboard handler for divider; India legend and layer controls scroll vertically with max heights; actual behavior not tested |

The results demonstrate that a source inspection and a limited text extraction lead to different levels of confidence. These are not independent experimental evidence of accessibility compliance. The student's Russia map includes a name search, two separate panels, data filters, responsive stacking, and a settlement visibility toggle. A searchable, screen-reader-friendly table would be a useful additional improvement.
