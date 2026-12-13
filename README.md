# Falcon 9 first-stage landing analysis

Sage Avery Chesterfield, IBM Applied Data Science Capstone

Can historical launch records predict a successful first-stage landing? The course label includes successful ocean tests, so positive predictions do not guarantee a reusable booster.

## Reproduce the results

Extract the archive and open this folder in VS Code with the Python and Jupyter extensions. The notebooks use Python 3.12. On Windows, run these commands from the project folder.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe dashboard.py
```

Open the local URL printed by Dash. The dropdown updates the pie and scatter plots. The payload slider applies to the scatter plot. Stop the server with Ctrl+C.

Select the .venv kernel for each notebook and run all cells in order. Each notebook reads its own frozen inputs from data/ and writes results alongside the notebook. The three generated data tables match the corresponding course inputs. Open sites.html, records.html and proximity.html in a browser with internet access for map tiles and scripts. GitHub previews can suppress interactive output.

## Project files

| Notebook | Analysis |
| --- | --- |
| 01_SpaceX_API.ipynb | Archived API launch and lookup files, 90 filtered flights |
| 02_Web_Scraping.ipynb | Wikipedia revision 1027686922, 121 numbered flights |
| 03_Data_Wrangling.ipynb | Landing labels and missing values |
| 04_EDA_SQL.ipynb | Ten queries over 101 mission records |
| 05_EDA_Visualization.ipynb | Six exploratory charts and 83 numeric features |
| 06_Launch_Site_Map.ipynb | Three Folium maps of the 56-record geography sample |
| 07_Machine_Learning.ipynb | Four classifiers, cross-validation and held-out evaluation |

The decision tree led cross-validation at 87.7%. All four models classified 15 of 18 test flights correctly. This is a retrospective classroom exercise. Reuse counts and other historical fields would need a preflight availability check before deployment.

## Sources

IBM Skills Network supplied the labs and course datasets. Exact source addresses appear in data/sources.json. The archived [Wikipedia launch list](https://en.wikipedia.org/w/index.php?title=List_of_Falcon_9_and_Falcon_Heavy_launches&oldid=1027686922) is by Wikipedia contributors under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The extracted table removes footnotes, separates dates and times, and normalizes payload weights. Map tiles come from Esri World Topographic Map and its contributors.
