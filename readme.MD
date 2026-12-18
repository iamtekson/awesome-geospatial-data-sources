# Open Geospatial Data Download Catalog

Below are the major sources of open geospatial data download sites. If you know more, please send a pull request to this repo.

- **[Copernicus Open Access Hub](https://dataspace.copernicus.eu/)**  
  The Copernicus Data Space Ecosystem provides access to Earth observation data from the Copernicus Sentinel satellites. Available products: Sentinel-1, Sentinel-2, Sentinel-3, Sentinel-5P.  
  **Data:** Sentinel (.tiff)

- **[GeoRank City Climate Normals](https://georank.place)**  
  Monthly climate normals for 478 world cities with coordinates: sunshine hours, mean and daytime-high temperature, rainfall, and outdoor-comfort hours (apparent temperature from temperature, humidity and wind). Sunshine bias-corrected against 219 published station normals. CC BY 4.0, no registration, DOI [10.5281/zenodo.21976372](https://doi.org/10.5281/zenodo.21976372).  
  **Data:** JSON
- **[Australian charities with coordinates](https://huggingface.co/datasets/gridpin/au-charities-geocoded)**  
  The ACNC Charity Register (file of 2026-11-22): 52,498 Australian charities with a point for each street address, geocoded offline, and the precision of each point.  
  **Data:** Parquet

- **[Canadian registered charities with coordinates](https://huggingface.co/datasets/gridpin/ca-charities-geocoded)**  
  The CRA List of Charities (2024 file): 65,923 Canadian charities with a point for each street address, geocoded offline, and the precision of each point.  
  **Data:** Parquet

- **[CKAN](https://demo.ckan.org/dataset)**  
  This is a demo site for CKAN, the leading Open Data portal software. Data hosted on this site might be deleted at any time!  
  **Data:** .geojson, kml, .geotiff, .shp, .csv

- **[ADSBiq Daily Aircraft History](https://adsbiq.com/api/other/parquet)**  
  Worldwide community-sourced ADS-B aircraft positions and state changes, published daily as compressed Parquet with checksums, schema documentation, a sample, and Data Package metadata under ODbL-1.0.  
  **Data:** Parquet
- **[Bible Places](https://github.com/christianpure/bible-data/tree/main/bible-places)**  
  The 1,246 places named in the Bible, from Genesis to Revelation, with coordinates, how certain each location is, names in 11 languages, and links to Pleiades and Wikidata. CC BY 4.0.  
  **Data:** .csv, .geojson

- **[China 5A Scenic Areas](https://github.com/tuansuwu/china-5a-scenic-areas)**  
  All 373 National 5A Scenic Areas in China — the top tier of the national tourism rating system — across 31 provinces and regions. Chinese and English names, pinyin, province, city, WGS 84 coordinates, and a per-record field documenting whether each coordinate came from Chinese Wikipedia, OpenStreetMap, Wikidata or manual approximation. CC BY-SA 4.0, no registration required.  
  **Data:** CSV, JSON

- **[CountyMapFinder US Multi-County ZCTA5 Dataset](https://countymapfinder.com/research/multi-county-zip-codes/)**  
  Open datasets cataloging all 10,195 US ZIP Code Tabulation Areas that cross two or more county boundaries (30.17% of 33,791 ZCTAs) and 137 cross-state ZCTAs, derived from 2020 US Census ZCTA relationship files reconciled to 2024 TIGER/Line county boundaries and Connecticut's 9 Planning Regions. CC BY 4.0, direct download with CORS enabled and no registration required.  
  **Data:** CSV, JSON, state-level summary tables, cross-state ZCTA table

- **[Crime Brasil](https://crimebrasil.com.br)**  
- **[Mapbase](https://mapbase.dev/)**  
  Location registry API for official locations, custom zones, hierarchy, geometry, and SEO-ready location context.  
  **Data:** JSON REST API, TypeScript SDK

  Brazilian crime-data platform with geocoded incidents from state police sources. Neighborhood-level (2.99M incidents, 79,024 neighborhoods) in Rio Grande do Sul, municipality-level for Minas Gerais and Rio de Janeiro, federal highway accidents (PRF DATATRAN) for all 27 states.  
  **Data:** GeoJSON, CSV, Parquet, REST API (JSON)

- **[data.gov.au](https://data.gov.au/)**  
  Data.gov.au is the central source of Australian open government data. Anyone can access the anonymized public data published by federal, state, and local government agencies.  
  **Data:** csv, kml, shp, shapefile, xls, MapInfo, wms, wfs, csv, pGDB, tab, dat, misc, ArcGIS-grid, %grid%, %dat%, %tab%, %misc%

- **[DIVA-GIS](https://www.diva-gis.org/Data)**  
  DIVA-GIS is a free computer program for mapping and geographic data analysis. With DIVA-GIS, you can make maps of the world or very small areas using state boundaries, rivers, satellite images, and the locations of sites where an animal species was observed.  
  **Data:** administrative boundaries, roads, railroads, altitude, land cover, population density, elevation data (90m resolution), global climate data

- **[Dubai Metro and Tram open data](https://github.com/taza-ae/dubai-metro)**  
  Every Dubai Metro and Tram line and station with opening and renaming dates, the planned Blue Line, and monthly trips per station cleaned from RTA files. Made by Taza (taza.ae). CC BY 4.0; RTA-derived figures under the Dubai Open Data Licence.  
  **Data:** geojson, csv

- **[EOS Data Analytics](https://eos.com/)**
  EOS Data Analytics is a leading expert in satellite data analytics, with a deep focus on agriculture and forestry. Within sustainability vision, they use GIS data to globally drive business profits while preserving the environment.
  **Data:** Satellite data for vegetation, climate, and land cover

- **[FAO GeoNetwork](http://www.fao.org/geonetwork/srv/en/main.home)**  
  It is the portal of free GIS data from the United Nations. The focus of GeoNetwork is to improve global sustainable development, such as global agriculture, food security, and fisheries.  
  **Data:** agriculture, fisheries, land resource GIS data

- **[Flock Locations](https://flocklocations.com/data)**  
  Community-sourced locations of Flock Safety automated license plate reader (ALPR) cameras across the United States. Free download, CC BY 4.0.  
  **Data:** .csv, .geojson

- **[GADM](https://gadm.org/data.html)**  
  Global administrative boundaries, with extensive attribute sets. Covers countries and up to four levels of internal administrative boundaries (states, departments, counties, etc.).  
  **Data:** administrative boundary (.shp, .rds, .kml, geopackage)

- **[Geofabrik](http://download.geofabrik.de/)**  
  OSM data extracts that are updated daily.  
  **Data:** .shp, .geojson, OSM (.PBF)

- **[Global Forest Watch](https://www.globalforestwatch.org/)**
  Forest Monitoring Designed for Action.
  Global Forest Watch offers the latest data, technology and tools that empower people everywhere to better protect forests.
  **Data**: .csv

- **[Global Land Use Dataset](http://nelson.wisc.edu/sage/data-and-models/global-land-use/grid.php)**  
  Gridded data at 0.5-degree resolution showing population density, potential natural vegetation, cropland extent, grazing land extent, built-up land extent, crop extent (for 18 major crops), and land suitability for cultivation.  
  **Data:** vegetation, cropland extent, built-up land extent, etc.

- **[Google Earth Engine (GEE)](https://code.earthengine.google.com/)**
  Google Earth Engine combines a multi-petabyte catalog of satellite imagery and geospatial datasets with planetary-scale analysis capabilities. Scientists, researchers, and developers use Earth Engine to detect changes, map trends, and quantify differences on the Earth's surface. Earth Engine is now available for commercial use, and remains free for academic and research use.
  **Data:** Satellite imagery (.tiff), vector files (.shp, .geojson)

- **[HOT Export Tool (OSM Data)](https://export.hotosm.org/en/v3/)**  
  The Export Tool is an open service that creates customized extracts of up-to-date OSM data in various files. Download and use the data simply by crediting the OpenStreetMap contributors.  
  **Data:** shapefile (.shp), GeoPackage (.gpkg), Garmin (.img), Google Earth (.kml), OSM (.pbf), MAPS.ME (.mwm), OsmAnd (.obf), MBTiles (.mbtiles)

- **[Humanitarian Data Exchange](https://data.humdata.org/)**  
  The Humanitarian Data Exchange (HDX) is an open platform for sharing data across crises and organizations.  
  **Data:** .shp, .tif, .csv, .xls, .pdf

- **[LandsatLook](https://landsatlook.usgs.gov/explore)**
  USGS portal to download and explore Landsat-related datasets.
  **Data:** Landsat (.tiff)

- **[Lifemap](https://lifemap.org.uk)**  
  Life expectancy and healthy life expectancy for every UK council from the Office for National Statistics, with confidence intervals and trends. Each row carries the ONS area code, so it joins straight onto ONS boundary files.  
  **Data:** .csv, .json

- **[LYRASENSE](https://lyrasense.com)**
  Unified access to 800+ geospatial data sources (90+ PB) with an agentic notebook for satellite data analysis.
  **Data:** Satellite imagery, vector data, climate data via Google Earth Engine integration

- **[Maaspeil](https://maaspeil.clardale.com/open-data)**  
  Water level (m NAP) and discharge (m³/s) of 9 measuring points on the river Meuse in the Netherlands, from Eijsden to Lith, with the 30-day minimum and maximum, refreshed every ten minutes. Derived from Rijkswaterstaat Waterwebservices. CC BY 4.0. Per measuring point, no coordinates.  
  **Data:** .csv, .json

- **[MapPull](https://mappull.zanevan.com/maps)**  
  Directory of 250,000+ public ArcGIS web maps and services from US counties, cities and state agencies, by state and place, including parcels, zoning, addresses, roads and flood zones. Finding and previewing layers is free; downloading a layer is paid.  
  **Data:** .shp, .dxf, .geojson, .kmz, .csv

- **[National Geospatial-Intelligence Agency (NGA) GEOnet Names Server (GNS)](https://geonames.nga.mil/geonames/GNSHome/index.html)**
  Use the Geographic Names Search Application to query the GNS database. Users can search, discover, view, and download geographic names from around the world. Search options allow for selections by name, country, administrative divisions, feature/name characteristics, and spatial filtering.
  **Data**: Geographic feature names worldwide

- **[Natural Earth](https://www.naturalearthdata.com/downloads/)**  
  Data themes are available in three levels of detail. For each scale, themes are listed on Cultural, Physical, and Raster category pages.  
  **Data:** cultural (.shp), physical (.shp), raster (.tif)

- **[MODIS (Moderate Resolution Imaging Spectroradiometer)](https://modis.gsfc.nasa.gov/)**
  MODIS (or Moderate Resolution Imaging Spectroradiometer) is a key instrument aboard the Terra (originally known as EOS AM-1) and Aqua (originally known as EOS PM-1) satellites.
  **Data:** Environmental data

- **[New Zealand registered charities with coordinates](https://huggingface.co/datasets/gridpin/nz-charities-geocoded)**  
  The New Zealand Charities Register (2026-11-28): 28,170 registered charities with a point for each street address, geocoded offline, and the precision of each point.  
  **Data:** Parquet
- **[Open Blank World Maps](https://github.com/world-geography/open-blank-world-maps)**  
  18 watermark-free blank political maps and zero-overlap numbered teacher answer keys covering all 195 sovereign countries (world + 5 continents) and 12 national Admin-1 divisions (US, Canada, Mexico, Brazil, UK, Germany, France, Italy, Spain, China, Japan, India), derived from Natural Earth. CC BY 4.0, no registration required.  
  **Data:** SVG, vector PDF (US Letter & A4), PNG, CSV catalog, JSON manifest

- **[Open Topography](https://opentopography.org/)**  
  Provides a portal to high spatial resolution topographic data and tools.  
  **Data:** point cloud, DEM (.tif), USGS 3DEP

- **[OpenWaterAtlas Spot–Climate–Species–Routes Dataset](https://openwateratlas.com/en/datasets/)**  
  An integrated open dataset joining 2,928 dive, kite, surf and freedive spots to per-spot daily climate aggregates (Open-Meteo + ERA5), 112,548 OBIS + GBIF marine species observations within 5 km, and the 34,876-route OpenFlights direct-route airline graph. v1.0.0 on Zenodo, CC-BY 4.0, DOI 10.5281/zenodo.20668393.  
  **Data:** .csv (Zenodo, Kaggle), .parquet (HuggingFace)

- **[OS Data Hub](https://osdatahub.os.uk/downloads/open)**
  Great Britain’s Geospatial Data platform. Supports APIs and UI to download the dataset.
  **Data:** .shp, .geopackage, .tiff

- **[OSM Metro Extracts](https://www.interline.io/osm/extracts/)**  
  City-sized extracts of the OpenStreetMap dataset, updated weekly for cities across the world.  
  **Data:** .geojson, OSM (.PBF)

- **[PALSAR Forest/Non-Forest Map](https://www.eorc.jaxa.jp/ALOS/en/palsar_fnf/fnf_index.htm)**  
  A very detailed (50m resolution) forest map for the whole globe, created from SAR data.  
  **Data:** PSRFITS

- **[Park Atlas](https://theparkatlas.com/data/)**  
  U.S. National Park System units with designation, states, 2025 recreation visits, entrance fees and coordinates, built from National Park Service data and rebuilt nightly. CC0.  
  **Data:** .csv

- **[Rivierpeil](https://rivierpeil.clardale.com/open-data)**  
  Water level of 36 gauging stations on the river Rhine from Konstanz to Lobith, with river kilometre, 24-hour trend, 30-day minimum and maximum and long-term low/mean/high values, refreshed every 15 minutes. Derived from Pegelonline (WSV). CC BY 4.0. Per station, no coordinates.  
  **Data:** .csv, .json

- **[SASPlanet](https://gisenglish.geojamal.com/2018/06/download-sas-planet-nightly-all.html)**  
  SASPlanet is a program designed for viewing and downloading high-resolution satellite imagery and conventional maps submitted by such services as Google Maps, DigitalGlobe, Kosmosnimki, Yandex.Maps, Yahoo! Maps, VirtualEarth, Gurtam, OpenStreetMap, eAtlas, Genshtab maps, iPhone maps, Navitel maps, Bing Maps (Bird's Eye), etc.  
  **Data:** high-resolution satellite imagery (.kmz, .png, .jpeg, .geotiff)

- **[Terra Populus](https://terra.ipums.org/)**  
  Terra Populus (TerraPop) integrates census data from over 160 countries around the world, spanning up to six decades for household-level and aggregate data for more than 80 countries.  
  **Data:** environmental, land use, land cover, climate

- **[Tokyo Condo Explorer (free sample)](https://github.com/japandigitalworks/tokyo-condo-explorer)**  
  English dataset and demo of official Tokyo condominium transaction records (MLIT, Japan) by ward, with a free 1,000-record 2025 sample. Past transactions, not asking prices.  
  **Data:** CSV

- **[TossMap](https://tossmap.com/data/)**  
  Verified US household drop-off data (source URL and last-checked date on every record). Free sample at https://tossmap.com/data/. Agents pay per call via x402 with no account: https://api.tossmap.com/llms.txt  
  **Data:** .csv, .json (free 10-listing sample), REST API, MCP  

- **[UNEP Environmental Data Explorer](http://geodata.grid.unep.ch/)**  
  The Environmental Data Explorer is the authoritative source for datasets used by UNEP and its partners in the Global Environment Outlook (GEO) report and other integrated environment assessments.  
  **Data:** climate, disaster, ecosystem, etc. (mostly global extent)

- **[UNEP GEOdata](https://datacore-gn.unepgrid.ch/geonetwork//srv/eng/catalog.search;jsessionid=3FD1A35F6A0389D6E61AD45A13DC4483#/home)**  
  A wide range of data from the United Nations Environment Programme, including Nighttime Lights, Pollutant Emissions, Commercial Shipping Activity, Protected Areas, and Administrative Boundaries.  
  **Data:** environment, oceans, elevation, society, climatology, meteorology

- **[UNEP WCMC](http://datadownload.unep-wcmc.org/datasets)**  
  Variety of datasets from the United Nations Environment Programme, including global wetlands, global distribution of coral reefs, mangrove distributions, and more.  
  **Data:** dryland, biogeographic, mountains, forest, wetland

- **[US tax-exempt organizations with coordinates](https://huggingface.co/datasets/gridpin/us-nonprofits-geocoded)**  
  The IRS Exempt Organizations Business Master File (2026-11-10 extract): 1.6 million US nonprofits with a point for each street address, geocoded offline, and the precision of each point.  
  **Data:** Parquet

- **[USGS Earth Explorer](https://earthexplorer.usgs.gov/)**  
  For satellite and aerial imagery, the USGS Earth Explorer is one of the largest free sources of data.  
  **Data:** Landsat (.tiff), Sentinel (.tiff), DEM (.tiff), point cloud (.tiff), aerial imagery

- **[Wilderness Atlas](https://wildernessatlas.com/data/)**  
  1,523 U.S. national wildlife refuges, wilderness areas, national forests and BLM conservation units with agency, acreage and a point inside each boundary. CC0.  
  **Data:** .csv, .geojson

- **[World Borders Dataset](http://thematicmapping.org/downloads/world_borders.php)**  
  World country borders with attributes including country codes (FIPS, ISO, etc.), area, and populations.  
  **Data:** administrative boundary (.shp)

- **[WorldClim](https://www.worldclim.org/data/index.html)**
  WorldClim is a database of high spatial resolution global weather and climate data. These data can be used for mapping and spatial modeling.
  **Data:** Global climate data: temperature, precipitation, and more

- **[World Resources Institute (WRI)](https://www.wri.org/data/data-products)**  
  WRI has long been committed to providing open access to reliable data for actionable change. In support of that mission, WRI has worked with dozens of partners to build a suite of data products that take data from across the institute and around the world to break down siloes and enable transparent decision making.
  **Data:** Environmental and socio-economic data (tiff)

### Geospatial APIs and Services

- **[AI Agent by TerraLab](https://terra-lab.ai/ai-agent)** ([GitHub](https://github.com/TerraLabAI/QGIS_AI-Agent))
  QGIS plugin that finds open data for you from plain-English requests, through 73 connectors (OpenStreetMap, Copernicus, NASA, USGS, IGN, Overture, Planetary Computer and others).
  **Data:** Vector and raster open data loaded into the open QGIS project, each dataset with its licence

- **[DC Hub](https://dchub.cloud)** ([GitLab](https://gitlab.com/azmartone671/dchub-mcp-server))
  DC Hub is the orchestration layer for data center and energy intelligence: start with execute_plan for electricity prices and power grid questions. It also publishes the Data Center Power Index (DCPI). Remote MCP server at `https://dchub.cloud/mcp`, plus a REST API. DCHUB_API_KEY is optional.
  **Data:** Data-center facilities and markets, power grid and interconnection queues, gas and fiber infrastructure (JSON via MCP/REST)

- **[No Stairs Please](https://nostairsplease.com/mcp)**
  Public live-music venue directory and remote MCP server at `https://nostairsplease.com/mcp` covering 1,700+ independent venues across the US and Canada.
  **Data:** Venue coordinates, city/state, capacity, accessibility notes, and booking contacts (JSON via MCP)

- **[emem](https://emem.dev)** ([GitHub](https://github.com/Vortx-AI/emem))
  Public MCP/HTTP service for signed geospatial facts and receipt-backed place queries for AI agents.
  **Data:** Elevation, land cover, surface water, vegetation, built-up context

- **[Flood Zone Lookup (FEMA flood map)](https://github.com/theluckystrike/flood-zone-lookup-fema-flood-map-mcp)**
  MCP server that returns the FEMA flood zone for any US street address or latitude/longitude, read at call time from the FEMA National Flood Hazard Layer (addresses geocoded with the U.S. Census Bureau geocoder). No API key. Tools: `flood_zone_lookup`, `flood_zone_nearby`, `flood_zone_explain`.
  **Data:** Flood zone code, Special Flood Hazard Area yes or no, base flood elevation or depth, FIRM panel, LOMRs, distance to the nearest high-risk and moderate-risk zones (JSON via MCP)

- **[Lake Level](https://lakelevelnow.com)** ([GitHub](https://github.com/theluckystrike/lake-level-mcp))
  MCP server for live US lake and reservoir levels, read at call time from USGS, USACE, CDEC, Reclamation and TWDB gauges. Covers 44 lakes in 12 states, including Lake Mead, Lake Powell, Lake Travis, Shasta, Oroville and Kentucky Lake. No API key. Tools: `search_lakes`, `get_lake_level`, `get_lake_history`, `compare_lakes`.
  **Data:** Current elevation, change over 24 hours, 7 days and 30 days, feet below full pool, the operator seasonal target where published, percent full where the agency publishes storage, daily or weekly history up to 365 days, gauge id and source URL (JSON via MCP)

- **[No Stairs Please](https://nostairsplease.com)** ([MCP](https://nostairsplease.com/mcp))
  Live-music venue directory and remote MCP server covering small stages across all 50 US states, with geographic coordinates, capacity, booking contacts, and stage accessibility.
  **Data:** Venue locations, state/city coverage, capacity, booking contacts, and accessibility notes (JSON via MCP)
- **[Geoscience Data Portals](https://github.com/XploraHub/geoscience-data-portals)**
  A catalogue of government geoscience portals (geological surveys and mines departments) in Australia, Canada, the US, the UK, Ireland, the Nordics, Saudi Arabia and India. Each entry gives what the portal holds, how to get the data, the licence as stated and when it was last checked. Includes QGIS connection files for the portals' WMS and WFS services. CC BY 4.0.
  **Data:** CSV, GeoJSON, QGIS XML, WMS, WFS
- **[Last Frost Date and Hardiness Zone](https://github.com/theluckystrike/last-frost-date-hardiness-zone-mcp)**
  MCP server for the USDA 2023 Plant Hardiness Zone Map by ZIP code and frost dates computed from 30 seasons of Open-Meteo daily history at the ZIP or place location. No API key. Tools: `hardiness_zone`, `frost_dates`, `frost_forecast`, `planting_calendar`.
  **Data:** USDA hardiness zone and its average coldest winter temperature range, median and 1-in-10 last spring and first fall frost dates, growing season length, frost forecast (JSON via MCP)

### References

1. [https://freegisdata.rtwilson.com/](https://freegisdata.rtwilson.com/)
2. [https://gisgeography.com/best-free-gis-data-sources-raster-vector/](https://gisgeography.com/best-free-gis-data-sources-raster-vector/)
