# Metadata Dictionary

## Building data collection

[Source](https://github.com/buds-lab/building-data-genome-project-2/wiki/Building-data-collection)

The collection of the metadata and whole building meter data from the various sites outlined in Table 1 from the attached paper was done by the author team of this paper from September 2017 until May of 2019. Seven of the sites from this list are online data sources that were found online and are freely downloadable without the use of login credentials. These sites are considered open access data sources and are publicly available. Table from that paper outlines these seven sites and the online link to the main downloading interface for the data. The remaining twelve sites did not have online, publicly available data feeds and therefore there were facilities management professionals involved in the process of data collection and organization for those subsets. Data collection from these sites was a manual process that included site visits, in-person meetings, and data collection workshops, numerous digital communications via video calls and emails. The raw meter data for these sites was downloaded and provided to the technical team usually via emailing flat files. These raw data sources are not included in the data repository, however, the process of convergence, cleaning, and normalization is included in the subsequent subsections of this paper.

## Features

[Source](https://github.com/buds-lab/building-data-genome-project-2/wiki/Metadata-features)

| Column Name | Definition |
| Column Name | Definition |
|------------------------ |------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `building_id` | Building code-name with the structure SiteID_SimplifiedUsage_UniqueName. |
| `site_id` | Animal-code-name for the site. |
| `building_id_kaggle` | Building ID used for the Kaggle competition (numeric). |
| `site_id_kaggle` | Site ID used for the Kaggle competition (numeric). |
| `primaryspaceusage` | Primary space usage of all buildings is mapped using the Energystar scheme building description types. |
| `sub_primaryspaceusage` | Energystar scheme building description types subcategory. |
| `sqm` | Floor area of building in square meters (m²). |
| `sqft` | Floor area of building in square feet (sqft). |
| `lat` | Latitude of building location to city level. |
| `lng` | Longitude of building location to city level. |
| `timezone` | Site's timezone. |
| `electricity` | Presence of this kind of meter in the building. Yes if affirmative, NaN if negative. |
| `hotwater` | Presence of this kind of meter in the building. Yes if affirmative, NaN if negative. |
| `chilledwater` | Presence of this kind of meter in the building. Yes if affirmative, NaN if negative. |
| `steam` | Presence of this kind of meter in the building. Yes if affirmative, NaN if negative. |
| `water` | Presence of this kind of meter in the building. Yes if affirmative, NaN if negative. |
| `irrigation` | Presence of this kind of meter in the building. Yes if affirmative, NaN if negative. |
| `solar` | Presence of this kind of meter in the building. Yes if affirmative, NaN if negative. |
| `gas` | Presence of this kind of meter in the building. Yes if affirmative, NaN if negative. |
| `industry` | Industry type corresponding to building. |
| `subindustry` | More detailed breakdown of Industry type corresponding to building. |
| `heatingtype` | Type of heating in corresponding building. |
| `yearbuilt` | Year corresponding to when building was first constructed, in the format YYYY. |
| `date_opened` | Date building was opened for use, in the format D/M/YYYY. |
| `numberoffloors` | Number of floors corresponding to building. |
| `occupants` | Usual number of occupants in the building. |
| `energystarscore` | Rating of building corresponding to building energystar scheme (Energy Star Score). |
| `eui` | Energy use intensity of the building (kWh/year/m²). |
| `site_eui` | Energy (Consumed/Purchased) use intensity of the site (kWh/year/m²). |
| `source_eui` | Total primary energy consumption normalized by area (Takes into account conversion efficiency of primary energy into secondary energy). |
| `leed_level` | LEED rating of the building (Leadership in Energy and Environmental Design), most widely used green building rating system. |
| `rating` | Other building energy ratings. |
