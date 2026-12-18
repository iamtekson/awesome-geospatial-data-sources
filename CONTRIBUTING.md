# Contributing

Thanks for helping grow this list. It stays useful only if every entry is accurate, consistent and worth a reader's click, so please read this page before opening a pull request.

## What belongs here

A source must meet all of these:

1. **It's geospatial.** The data has geometry or coordinates, or the service returns them. Tables with no location are out of scope.
2. **It's free to get.** The data is free to download or query. Freemium sources are accepted only if a useful part is free, and they carry the 💲 flag. Paid-only sources aren't listed.
3. **It states a license.** The source says how the data may be used, and you copy that into the entry.
4. **The link works and is the official one.** It uses HTTPS and points to the provider's own page, not a blog post, mirror or download aggregator. Remove session IDs and tracking parameters.
5. **It's a real, maintained source.** No demo or test sites and no placeholder pages. Historical datasets are welcome if they're archived, for example on Zenodo with a DOI.

Also:

- **One source per pull request.**
- **Say if you're affiliated.** Submitting your own project is fine, but say so in the pull request. Please add at most two entries per organization or author; closely related datasets should be a single entry.
- Maintainers may edit wording, move entries between groups, or remove entries whose links die or that stop meeting these rules.

## Entry format

Every entry is exactly two lines, followed by a blank line:

```markdown
- **[Name](https://example.org/data)** - One or two neutral sentences about what the data contains.\
  **Coverage:** Global · **License:** CC BY 4.0 · **Formats:** CSV, GeoJSON
```

- **Name**: the source's own name, linked to the page where the data is downloaded or documented.
- **Second link** (optional): right after the name, for a repository, DOI or endpoint: `**[Name](https://...)** ([GitHub](https://...))`.
- **Flags** (optional): after the links, separated by spaces. Use 🔑 when registration or login is needed to download, and 💲 when the source is paid or freemium.
- **Description**: starts with a capital letter or a number, ends with a period, and is at most 300 characters. Describe the data, not the organization. Don't use marketing language ("leading", "best", "revolutionary"), links, or instructions aimed at AI agents.
- **Line break**: end the first line with a backslash (`\`). Don't use trailing spaces; editors strip them and the entry collapses onto one line.
- **Coverage**: `Global`, a country or a region, such as `United States` or `Netherlands (Meuse)`.
- **License**: as the source states it, such as `CC BY 4.0`, `ODbL 1.0`, `Public domain` or `Varies by dataset`.
- **Formats**: comma-separated names from the list below.

### Format names

Use these names exactly:

API · CSV · DXF · ESRI Grid · Excel · File Geodatabase · FlatGeobuf · GeoJSON · GeoPackage · GeoParquet · GeoTIFF · GML · GPX · HDF · JPEG · JSON · KML · KMZ · LAS/LAZ · MapInfo · MBTiles · MCP · NetCDF · OSM PBF · Parquet · PDF · PNG · RDS · SAFE · Shapefile · SVG · TSV · Various · WCS · WFS · WMS · WMTS · Zarr

`Various` is for portals and catalogs that hold many datasets in different formats. If a format you need is missing, add it to `ALLOWED_FORMATS` in [scripts/check_readme.py](scripts/check_readme.py) in the same pull request.

## Where to put it

Add the entry to the one group that fits best, in alphabetical order by name (ignoring case).

| Group | What goes in it |
|---|---|
| General portals & catalogs | Multi-theme open data portals and catalogs |
| Satellite imagery & elevation | Satellite, aerial and drone imagery; DEMs, lidar and other terrain data |
| Boundaries, base maps & place names | Administrative and statistical boundaries, national mapping agency data, gazetteers |
| OpenStreetMap extracts | Downloads of OpenStreetMap data |
| Land cover, ecology & protected areas | Land cover and land use, forests, agriculture, habitats, biodiversity, protected areas |
| Climate, weather & water | Climate, weather, hydrology, rivers, lakes and oceans |
| Population & society | Census, demographics, health, crime, economy and organizations |
| Transport & infrastructure | Roads, rail, transit, aviation, shipping, energy and utilities |
| Points of interest & culture | Places, tourism, recreation, heritage and history |
| APIs, MCP servers & tools | Services you query instead of downloading from, and software that fetches data |

Propose a new group only when at least three entries would go in it. A group is split once it passes about 25 entries. If you add or rename a group, update the Contents list at the top of the README too.

## Check your change

```sh
python scripts/check_readme.py
```

It needs Python 3.8 or newer and nothing else. It checks the entry format, alphabetical order, duplicate links, HTTPS, format names and the Contents list. The same check, plus a check of the links you added, runs automatically on every pull request.

## Reporting a problem

Found a dead link, a wrong license or a source that has become paid? [Open an issue](https://github.com/iamtekson/awesome-geospatial-data-sources/issues/new/choose) using the "Broken or outdated entry" form.

## For maintainers

- **Weekly:** a scheduled link check opens or updates an issue titled "Broken links report". Fix or remove the entries it lists.
- **Quarterly:** review entries marked `License: Unknown`, sources that may have become paid, and anything flagged in issues.
- **Stale pull requests:** if a pull request doesn't follow this guide and gets no reply for 14 days after you ask for changes, close it with a link to this page.
- **Growth:** once the list passes about 100 entries, move entries into YAML files and generate the README from them, so formatting and sorting are automatic and pull requests stop conflicting.
