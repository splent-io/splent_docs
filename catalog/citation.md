---
layout: default
title: citation
parent: Feature catalog
permalink: /catalog/citation
feature: splent_feature_citation
---

# citation
{: .no_toc }

How a hub's datasets are cited and described. A published dataset is described once, as a record, and every format writes that record, with real dates and the relations between its versions. It also draws the QR codes, says what a dataset's one landing is, and keeps the hub's own references, its "Cite us", as data.

- **Package** [`splent-io/splent_feature_citation`](https://git.splent.io/splent-io/splent_feature_citation)
- **Requires** dataset 0.8.0 or later
- **Works with** public
- **In the OpenHubs line** optional, in `repositorio`

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## One record, every format

| Key | What | Media type |
|-----|------|------------|
| `bibtex` | BibTeX | `application/x-bibtex` |
| `ris` | RIS | `application/x-research-info-systems` |
| `apa`, `text` | APA 7, and a sentence | `text/plain` |
| `csl` | CSL-JSON | `application/vnd.citationstyles.csl+json` |
| `datacite` | DataCite JSON | `application/vnd.datacite.datacite+json` |
| `jsonld` | schema.org JSON-LD | `application/ld+json` |
| `turtle`, `rdfxml` | RDF, from one rdflib graph | `text/turtle`, `application/rdf+xml` |

Issued is when the version was published; created and modified when its draft was made and last changed. A version names its concept DOI, the version before it and the one after. `/datasets/<id>/cite/<format>` answers a published dataset in a format, `?download=1` as a file, and a draft, a withdrawn dataset or one nobody may read is a 404. A feature adds a format with `register_format`.

The landing's signposting has one cite-as, the version's DOI, a describedby per description, an item per file, and the latest, predecessor and successor versions.

## QR codes and identity

`/datasets/<id>/cite/qr.png` (or `.jpg`, `.svg`) carries the DOI's doi.org address, which resolves wherever the hub moves, or the landing a provider of identifiers of the hub's own names. It is drawn once per address, format and logo, cached in redis's cache when the product has it, and its ETag lets a browser get a 304 without the image being looked up. The dialog names it by the identifier it carries, as dataset's `identifier_label` does: "QR code of the DOI", or of the ID.

`identity.py` says what a dataset is: its one landing, `/doi/<doi>/`, what it is cited as, and where it stands among the public versions of its lineage. `latest_for_concept(doi)` is the newest public version of a concept DOI. `/sitemap/datasets.xml` lists the landing of every public version.

## Cite us

The hub's own references are rows of `citation_reference`, which every citing format writes. A product keeps them in a TOML file its `CITATION_REFERENCES_FILE` names, and the seeder or `references-load` loads it, updating each by its key, all of a file or none.

```toml
[[reference]]
key = "uvlhub"
label = "UVLHub"
title = "UVLHub: A feature model data repository using UVL and Open Science principles"
authors = ["Romero-Organvidez, David", "Galindo, José A."]
container = "Journal of Systems and Software"
year = 2024
doi = "10.1016/j.jss.2024.112150"
```

`/cite-us` lists them, and the home page's "Cite us!" card (`home.aside`) names them.

## Taking over from dataset

dataset still answers uvlhub 2.12's addresses itself (`/doi/<doi>/bibtex`, the QR routes, the landing's content negotiation), since they are frozen. When the product has citation, those routes ask its `CitationService` for what they answer, so the formats are written once.

## Parameters

| Parameter | Type | Default | Bind | What it decides |
|-----------|------|---------|------|-----------------|
| `CITATION_QR_LOGO` | str | `""` | derivation | An image in the product's static folder for the middle of the QR codes. |
| `CITATION_QR_CACHE_SECONDS` | int | `86400` | derivation | How long a browser may keep a QR code, in seconds. From `0` to `31536000`. |
| `CITATION_REFERENCES_FILE` | str | `""` | derivation | A TOML file of the hub's own references, from the product's package. |
| `CITATION_HOME_CARD` | bool | `true` | derivation | Whether the home page has the Cite us! card. |

## Commands

| Command | What it does |
|---------|--------------|
| `splent feature:citation references-load [FILE]` | Load the hub's references, its 'Cite us', from a TOML file (FILE, or the one CITATION_REFERENCES_FILE names), updating each by its key. |

## See also

- [dataset](/catalog/dataset), whose records it describes.
