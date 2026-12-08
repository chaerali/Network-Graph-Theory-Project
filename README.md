# Political Network Analysis: The Italian Parliament

## 1. Project Introduction and Aim

This project applies network analysis to the Italian Parliament and studies whether political network structure is associated with parliamentary efficiency.

The central objective is to understand how collaboration patterns among legislators relate to the time and number of steps required to approve laws. The repository contains code for collecting parliamentary data, constructing networks, calculating network metrics, detecting communities, and producing visualizations.

The source report states that the research modeled the XIV through XIX legislative terms for both the Chamber of Deputies and the Senate.

## 2. Data Used

The primary data consists of public bill sponsorship and co-sponsorship records scraped from the Italian Senate and Chamber of Deputies institutional websites.

For each legislative term and chamber, the data includes:

- Members of parliament.
- Parliamentary groups.
- Bill sponsors.
- Bill co-sponsors.
- Chamber-specific bill identifiers.
- Government-sponsored bills, which were excluded to retain member-to-member collaboration.

The project collected data from the XIV legislative term through the XIX legislative term. Data cleaning distinguished first names and surnames and associated each member with the last parliamentary group recorded for that member. Members were grouped into mixed, left-wing, centre-left, centre, centre-right, and right-wing categories.

Additional efficiency data was collected from official parliamentary sources. It includes proposal dates, final approval dates, law classifications, bill types, and chamber-transfer steps. These fields support calculations of average approval time and average number of chamber transfers.

The repository includes cleaned collaboration and parliamentary-group datasets for legislative terms XIV–XIX, plus scraping, cleaning, network, and chart notebooks.

## 3. Models and Methods Used

A weighted and undirected co-sponsorship network was created for each chamber and legislative term:

- Nodes represent parliamentarians.
- Edges represent collaboration through co-sponsorship of the same bill.
- Edge weights represent the number of collaborative co-sponsorship interactions.

The Louvain algorithm was used for community detection in weighted networks. It optimizes modularity by iteratively assigning nodes to communities.

The project measures:

- Density: the ratio of existing connections to possible connections.
- Modularity: the strength of division into detected communities.
- Homophily or assortativity: the tendency of connected members to belong to the same political group.
- Betweenness centrality: the extent to which a node lies on shortest paths between others.

Parliamentary efficiency is compared using average approval days and the average number of chamber steps. Additional work considers betweenness centrality and super-node or bridge analysis. A regression analysis was considered, but multicollinearity among density, homophily, and modularity reduced its interpretability.

## 4. Project Conclusions

The report concludes that networks with lower density and higher homophily appeared in the XVIII and XIX legislative terms, when election rules were predominantly proportional. In these settings, legislators tended to collaborate with a smaller set of colleagues and with colleagues sharing similar political views.

The XIV legislative term, governed by a more majority-based system, showed higher density and homophily close to zero. Its members tended to collaborate with a broader set of colleagues across heterogeneous political groups.

The intermediate XV–XVII legislative terms generally showed values between these two patterns.

The project found that the parliament appeared more efficient in the later terms according to average approval time and chamber steps, when density was lower and homophily was closer to one. It cautions that diversity may be associated with lower efficiency, but legislative efficiency is also affected by other variables and the limited number of legislative terms. The report also identifies the short XV term as a biased case and the XIX term as an early-stage parliament with limited elapsed time.

Betweenness-centrality values were not significant enough to identify influential bridges in most terms. The XVIII term had somewhat more relevant values, but removing its highest-betweenness politicians did not substantially change the network structure.

The report concludes that the model provides useful insights into parliamentary structure and efficiency and could be extended to countries with different electoral systems.

## Running Locally

1. Install dependencies: `python -m pip install -r requirements.txt`
2. Run `python verify_data.py` from this directory.
3. Change to `Simulation/` before running `data_cleaning.ipynb`, `networks.ipynb`, or `charts.ipynb`.

A fallback XVIII-term senator party file is saved as `Simulation/senatori 18_ completo con posizione.csv`. It derives from local Senate party data and prevents the notebook’s former missing-file reference from stopping execution at that cell. Institutional scraping notebooks are optional and require live access to Italian parliamentary websites.
