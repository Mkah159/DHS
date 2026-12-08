---
layout: single
title: "Assignment 3: Mapping Occupations in Sacramento in 1920 Using AI"
date: 2026-11-30
author_profile: true
---

# Mapping Occupations in Sacramento in 1920 Using AI

**Mohamed Alharbi and Ahmed Alharbi**

## Introduction

For this assignment, we explored how artificial intelligence can help turn historical documents into structured data that can be used for spatial analysis. We selected the Sacramento City Directory from 1920, which contains information about residents, their occupations, and their addresses. Our main goal was to understand how different occupations were distributed across Sacramento and how large language models (LLMs) could help us extract and organize historical information.

Unlike Assignment 2, where we identified geographical locations in a literary text, this assignment required us to create our own dataset from a historical source. We had to decide what information to extract, how to organize it, and how to represent it on a map.

We used ChatGPT for data extraction and cleaning assistance, Python for geocoding, and Folium to create an interactive map. Throughout the process, we encountered several challenges that helped us understand both the advantages and limitations of using AI in digital humanities research.

## Historical Source and Page Selection

Our source was the [Sacramento City Directory of 1920](https://archive.org/details/sac-city-directory-1920). A city directory is a historical document that provides information about people, businesses, and organizations within a city.

We selected pages 10–15 from the alphabetical list of names. These pages contained a large number of residents and provided enough information to meet the assignment's target of approximately 300 or more records for pairs.

We chose consecutive pages to keep our selection consistent. We were surprised by how much information was available in a printed directory from more than 100 years ago. In addition to names and addresses, the directory included occupations, workplaces, and business information.

However, because we only selected six alphabetical pages, our dataset does not represent the entire population of Sacramento in 1920.

![Original directory pages]({{ '/assets/assignment3/figure1_source.png' | relative_url }})

*Figure 1. Original pages from the Sacramento City Directory, 1920.*

## Data Modeling

Before extracting the information, we needed to decide how to structure our dataset. Data modeling involves selecting and organizing information in a way that makes it useful for research.

We created columns for anonymous IDs, original occupations, cleaned occupations, occupational categories, original addresses, cleaned addresses, city, year, source page, latitude, longitude, and geocoding status.

Some of these values came directly from the directory, such as occupations and addresses. Other values, including occupational categories and geographical coordinates, were added during our research.

For example, the directory used the abbreviation "lab" for laborer and "clk" for clerk. We kept the original abbreviations in one column and placed the expanded occupations in another. This allowed us to preserve the historical information while making the dataset easier to understand.

We also created seven occupational categories:

- Agriculture
- Clerical, finance and management
- Industrial, construction and trades
- Other or uncertain
- Professional, education and public service
- Retail, hospitality and personal services
- Transportation and logistics

These categories were not directly provided by the original directory. They were decisions made during the data modeling process. Another researcher might organize the same occupations differently depending on their research question.

This shows that data modeling involves interpretation rather than simply copying information.

## AI-Assisted Data Extraction

We used ChatGPT to extract information from screenshots of the historical directory. Instead of uploading the entire document, we provided screenshots of the selected pages.

Our first screenshot contained four pages, but the text was too small to read accurately. We improved this by zooming in and providing clearer screenshots containing two pages each.

We then used a parsing prompt to explain exactly what information we wanted the AI to extract.

Our main extraction prompt was:

> Extract individual residents, occupations and residential addresses from the attached 1920 Sacramento City Directory screenshot. Preserve original abbreviations and provide expanded occupations separately. Exclude advertisements, businesses and organizations. Do not invent missing information. Mark uncertain readings. Include the original source page and anonymize personal names using unique IDs. Return structured CSV data.

The prompt helped define what information should be included and excluded. This was important because the directory contained advertisements and business listings alongside residential information.

Using ChatGPT allowed us to produce an initial dataset containing 452 records without entering every record manually.

The assigned 2025 article, *Retrieving Information from Unstructured Historical Sources Using Large Language Models*, discusses a topic closely related to our approach. Our project applies this general approach by transforming information from scanned historical pages into a structured table.

However, AI extraction is not always reliable. Historical fonts, abbreviations, and unclear images can cause difficulties. There is also a risk of hallucination, where an AI model generates information that is not present in the original source.

For this reason, AI should be treated as a research assistant rather than a completely reliable source of information.

![AI extraction prompt]({{ '/assets/assignment3/figure2_extraction.png' | relative_url }})

*Figure 2. A example of the extraction prompt and preliminary CSV output.*

## Data Cleaning and Enrichment

After extracting the data, we cleaned it with the assistance of ChatGPT. The original directory contained many abbreviations that needed to be expanded before the data could be used effectively.

For example, "521 P" was standardized as "521 P Street, Sacramento, California, USA." Similarly, "2151 2d av" was changed to "2151 2nd Avenue, Sacramento, California, USA."

We also organized occupations into the seven categories mentioned earlier. This process is known as data enrichment because we added information that made the original data more useful for analysis.

Our dataset reflects several principles discussed by Broman and Woo (2018) in their article *Data Organization in Spreadsheets*. For example, we organized each variable into a separate column, used consistent formats, and assigned a unique identifier to each record.

We retained both the original and cleaned values so that changes could be understood and checked against the historical source.

Another important decision was to keep individuals who shared the same address as separate records. Two people living at the same address might have different occupations, so removing them would result in a loss of information.

Although automated cleaning improved the dataset, it did not guarantee that every original transcription was correct.

![Cleaned historical dataset]({{ '/assets/assignment3/figure3_dataset.png' | relative_url }})

*Figure 3. The cleaned dataset showing original and standardized occupations and addresses.*

## Geocoding

The next step was converting historical addresses into geographical coordinates. This process is called geocoding.

We used Python in Google Colab with the GeoPy library and Nominatim, which uses OpenStreetMap data.

Our dataset contained 452 records, with 354 unique addresses selected for automatic geocoding. Some residents shared addresses, so we avoided sending the same request multiple times. We also used a cache to save the results and reduce unnecessary requests.

The geocoding process took approximately eight minutes and fifty seconds. The final results showed that 390 out of 452 records were successfully matched, giving us a geocoding success rate of 86.28%.

| Geocoding status | Number of records |
|---|---:|
| Matched | 390 |
| Needs review | 55 |
| Not attempted | 7 |
| Total | 452 |

Some historical addresses were difficult to match because street names, building numbers, and urban layouts may have changed since 1920. Certain addresses also included letters or fractional house numbers that were difficult for modern geocoding services to recognize.

We experienced connection problems with Google Colab during the process. Fortunately, we recovered the geocoded CSV file and the saved cache without needing to repeat the entire process.

We retained the unmatched records in the dataset but excluded them from the interactive map. This was preferable to assigning inaccurate or invented coordinates.

![Geocoding results]({{ '/assets/assignment3/figure4_geocoding.png' | relative_url }})

*Figure 4. Geocoding results showing an 86.28% success rate.*

## Spatial Visualization and Findings

We used Folium to create an interactive map of Sacramento. Each occupational category was represented by a separate layer, allowing users to display or hide specific groups.

The map included 390 geocoded records.

| Occupational category | Mapped records |
|---|---:|
| Industrial, construction and trades | 171 |
| Clerical, finance and management | 82 |
| Other or uncertain | 46 |
| Professional, education and public service | 33 |
| Retail, hospitality and personal services | 32 |
| Transportation and logistics | 19 |
| Agriculture | 7 |
| Total | 390 |

We used marker clustering to make the map easier to read when many records appeared close together. Users could also click individual markers to view occupations, historical addresses, and source page numbers.

During the mapping process, we encountered problems with the background map. OpenStreetMap displayed an access error, and another basemap requested an API key. We eventually switched to Esri World Street Map, which displayed correctly.

![OpenStreetMap background error]({{ '/assets/assignment3/figure5_map_error.png' | relative_url }})

*Figure 5. The OpenStreetMap access error encountered during visualization.*

When examining our final map, we noticed that many records were concentrated around central Sacramento. Other records were distributed toward the southern and eastern parts of the city.

Industrial, construction and trades was the largest occupational category in our mapped sample, while agriculture was the smallest.

The topic of Gregory et al. (2018), in *Modeling Space in Historical Texts*, is relevant to our project. Our map demonstrates how geographical information from historical texts can be organized and visualized to make spatial patterns easier to observe.

However, the map alone cannot explain why people lived in particular areas. Additional historical research would be needed to understand the reasons behind these patterns.

![Completed interactive map]({{ '/assets/assignment3/figure6_final_map.png' | relative_url }})

*Figure 6. Occupational distribution in Sacramento based on selected directory pages from 1920.*

### Interactive Map

Use the layer controls in the top-right corner to explore the seven occupational categories. Click on individual markers to view additional information.

<iframe src="{{ '/assets/assignment3/assignment3_map_esri.html' | relative_url }}" width="100%" height="600" style="border:1px solid #cccccc;" title="Interactive map of occupations in Sacramento in 1920" loading="lazy"></iframe>

[Open the interactive map in full screen]({{ '/assets/assignment3/assignment3_map_esri.html' | relative_url }})

## Ethical Considerations and Limitations

Although our source was published in 1920, it contained personal information about individuals. We therefore removed personal names and replaced them with anonymous identifiers in the dataset. However, removing names does not guarantee complete anonymity because the original directory remains publicly available.

Another limitation was the difference between historical addresses and modern geographical data. Successfully matching an address does not necessarily mean that the original building still exists or that its location has remained unchanged.

Furthermore, the occupational categories reflect our interpretation of the information. Some occupations could reasonably belong to more than one category. We also used only one AI model, so we cannot compare its accuracy with other models.

Our selection of only six alphabetical pages limits the conclusions we can draw. If we processed the entire directory, we could examine occupational distribution on a much larger scale. Comparing directories from different years could also reveal how Sacramento developed over time.

For a future project, an interesting source would be a collection of historical directories from Abu Dhabi. This could help researchers understand changes in businesses, occupations, and urban development over several decades.

## Conclusion

This assignment demonstrated how AI and geographical tools can transform historical documents into structured and interactive datasets.

We created a dataset of 452 historical records and successfully geocoded 390 of them according to our matching criteria. We then developed an interactive map containing seven occupational layers.

The project showed that AI can reduce the time needed for historical data extraction, but human decisions remain important throughout the process. Data cleaning, categorization, geocoding, and visualization all influence the final results.

Overall, this assignment helped us understand that historical data is not simply collected. It is also selected, organized, interpreted, and modeled according to the goals of the researcher.

## Project Files

The following files document the different stages of our project:

- [Original AI-extracted dataset (CSV)]({{ '/assets/assignment3/assignment3_extraction_draft.csv' | relative_url }})
- [Cleaned and anonymized dataset (CSV)]({{ '/assets/assignment3/assignment3_cleaned.csv' | relative_url }})
- [Final geocoded dataset (CSV)]({{ '/assets/assignment3/assignment3_geocoded.csv' | relative_url }})
- [Google Colab notebook (IPYNB)]({{ '/assets/assignment3/DHS_Assignment3_Geocoding.ipynb' | relative_url }})
- [Interactive map (HTML)]({{ '/assets/assignment3/assignment3_map_esri.html' | relative_url }})

## AI Usage Disclosure

ChatGPT was used to assist with data modeling, extracting and cleaning historical data, categorizing occupations, generating Python code, troubleshooting technical problems, and formatting the final Markdown post.

## References

- [Retrieving Information from Unstructured Historical Sources Using Large Language Models (2025)](https://doi.org/10.1017/chr.2025.10019). Computational Humanities Research, 1, e17.
- Gregory, I. N., Donaldson, C., Hardie, A., & Rayson, P. (2018). [Modeling Space in Historical Texts](https://research.birmingham.ac.uk/en/publications/modeling-space-in-historical-texts/). In The Shape of Data in Digital Humanities.
- Broman, K. W., & Woo, K. H. (2018). [Data Organization in Spreadsheets](https://doi.org/10.1080/00031305.2017.1375989). The American Statistician, 72(1), 2–10.
- [Sacramento City Directory (1920)](https://archive.org/details/sac-city-directory-1920). Internet Archive.
- [GeoPy Documentation](https://geopy.readthedocs.io/en/stable/).
- [Nominatim Usage Policy](https://operations.osmfoundation.org/policies/nominatim/).
- [Folium Documentation](https://python-visualization.github.io/folium/latest/).
- [Esri World Street Map](https://www.arcgis.com/home/item.html?id=e833fc01f447451f93ec0dfdfe12eed7).
