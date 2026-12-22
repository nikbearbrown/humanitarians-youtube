# Chapter 37 (Cancer Survivorship): Figure Fact-Check Report

Inputs: `Chapter_37_figures_inventory.md` (captions, consistency findings) and `Chapter_37_figures_blind_descriptions.md` (description made without seeing the caption). Neither file was edited. Date: 2026-12-17.

| Figure | Verdict | Reason | Sources |
|---|---|---|---|
| 37.1.1 (`/images/37-1.jpg`) | **Needs review** | The caption matches the description, with no conflicts, and its claims are Supported or Supported (simplified). But the description reports visual problems: the x-axis spacing is uneven in time (an 11-year step drawn the same width as the final 10-year step), and the y-axis has no 0. The chart's own source citations (IOM 2006; de Moor 2013) cannot account for its 2019 value (16.9 M, which matches the uncited 2019 ACS/NCI estimate) or its 2040 value (26.1 M, which matches the uncited 2016 Bluethmann et al. projection). The 26.1 M figure is also out of date: NCI's current projection is 26 million by 2040, from 2022 data. | cancer.gov: [Silver Tsunami blog (2016)](https://www.cancer.gov/news-events/cancer-currents-blog/2016/cancer-silver-tsunami); [infographic page](https://www.cancer.gov/number-of-us-cancer-survivors-infographic); [Cancer Statistics](https://www.cancer.gov/about-cancer/understanding/statistics); [OCS Statistics & Graphs](https://cancercontrol.cancer.gov/ocs/statistics); [SEER Archived News](https://seer.cancer.gov/news/archived-news.html); [NCI Dictionary: survivor](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/survivor); [NCI Reuse & Copyright](https://www.cancer.gov/policies/copyright-reuse) |

---

## Figure 37.1.1: Number of Cancer Survivors in the United States

**Caption (from the inventory, verbatim):**
> **Figure 37.1.1: Number of Cancer Survivors in the United States:** The number of cancer survivors has grown dramatically over the past several decades, a trend that is expected to continue as diagnosis and treatments improve. The number of cancer survivors in the United States is projected to grow to 26.1 million by 2040.
> Source: National Cancer Institute (NCI). Public domain.

### 1. Caption vs. blind description (by claim)

| # | Caption claim | Description | Status |
|---|---|---|---|
| C1 | The chart covers cancer survivors in the United States | Title: "NUMBER OF CANCER SURVIVORS IN THE UNITED STATES" | Shown |
| C2 | The number has grown dramatically over the past several decades | Blue area rises from about 3.6 M (1975) to about 16.9 M (2019), "curves upward more steeply over time" | Shown |
| C3 | The trend is expected to continue | Gold "PROJECTED CANCER SURVIVORS" area continues upward from 2019 to 2040 | Shown |
| C4 | …because diagnosis and treatments improve | The chart shows nothing about causes | Not shown (a claim about cause that a chart can't show; it is fact-checked below) |
| C5 | Projected to grow to 26.1 million by 2040 | 2040 endpoint is about 26.1 M; callout "26.1 MILLION CANCER SURVIVORS" | Shown |
| C6 | Source: NCI | Bottom-right credit "cancer.gov" | Shown (in part: the credit says "cancer.gov", not "NCI") |
| C7 | Public domain | Not shown | Not shown (a rights claim; checked below) |

**Classification: Match.** Nothing in the description conflicts with the caption. The one claim not shown (C4) is about cause, which a chart can't show, and C7 is a rights statement.

### 2. Fact-check of caption claims

All quotes below are exact text from raw HTML/JSON fetched with `curl`, converted to plain text by a local script. No summarizing tool was used.

| # | Claim | Verdict | Source | Supporting passage |
|---|---|---|---|---|
| C1/C2 | US survivor numbers have grown dramatically over several decades | **Supported** | https://www.cancer.gov/news-events/cancer-currents-blog/2016/cancer-silver-tsunami | "The number of long-term cancer survivors has continued to grow over the past several decades." |
| | | | https://www.cancer.gov/about-cancer/understanding/statistics | "As the overall cancer death rate has declined, the number of cancer survivors has increased." |
| | | | https://cancercontrol.cancer.gov/ocs/statistics (alt text of the current NCI 1975–2040 chart, which is a different image from this figure) | "Chart displays an increase from 3.7 million in 1975 to 18.1 million in 2022, and a projected increase to 26.0 million in 2040." |
| C3 | The trend is expected to continue | **Supported** | https://www.cancer.gov/about-cancer/understanding/statistics | "The number of cancer survivors is projected to increase to 26 million by 2040." |
| C4 | Continued growth is due to improved diagnosis and treatment | **Supported (simplified)** | https://www.cancer.gov/number-of-us-cancer-survivors-infographic (the cancer.gov page that hosts this same chart; this is the page's HTML text, not text inside the image) | "With the number of cancer survivors expected to continue growing as diagnosis and treatments improve, continued research will help us to understand and find ways to address the challenges that cancer survivors face." |
| | | | https://seer.cancer.gov/news/archived-news.html (June 11, 2019 entry) | "The authors hypothesize this growth in cancer survivorship is the result of a growing and aging population, as well as advances in early detection and treatment." |
| | | | https://www.cancer.gov/news-events/cancer-currents-blog/2016/cancer-silver-tsunami | "The aging of the U.S. population will result in a substantial increase in the number of older cancer survivors over the next quarter century…" |
| | *Note on C4* | | | The caption leaves out population growth and aging. In the NCI sources, these are a main driver of the projections, and the 2040 figure in particular comes from an aging-focused ("silver tsunami") analysis. The caption is not wrong, but it is simplified. The caption's wording closely follows the host page's sentence, so the SEER and blog passages are given as independent support. |
| C5 | Projected 26.1 million by 2040 | **Supported** (out of date; see §4) | https://www.cancer.gov/news-events/cancer-currents-blog/2016/cancer-silver-tsunami | "By 2040, the researchers estimated, the number of cancer survivors in the United States will increase by nearly 11 million: from 15.5 million in 2016 to 26.1 million in 2040." |
| C6 | Source is NCI | **Supported** | https://www.cancer.gov/number-of-us-cancer-survivors-infographic | "please credit the National Cancer Institute as the source and link to the original NCI product using the original product's title; e.g., “Number of Cancer Survivors in the United States was originally published by the National Cancer Institute.”" The chapter's `images/37-1.jpg` is **byte-identical** (SHA-1 `837aa8ca…7d7f18`, 75,397 bytes, 835×654) to `https://www.cancer.gov/sites/www/files/cgov_infographic/2020-08/number-of-us-cancer-survivors-chart.jpg`, which is the image on that page. |
| C7 | Public domain | **Supported (simplified)** | https://www.cancer.gov/policies/copyright-reuse | "Graphics explicitly credited to NCI are copyright-free and may be used without our permission. Please credit the National Cancer Institute as the source." NCI says "copyright-free", not "public domain", and asks for a link to the original product. The caption credit ("National Cancer Institute (NCI). Public domain.") gives no link or product title. |

### 3. Fact-check of things in the description that the caption doesn't mention

| # | Item from description | Verdict | Source | Supporting passage / note |
|---|---|---|---|---|
| D1 | The in-image caption: "NCI considers a person to be a cancer survivor from the time of diagnosis until the end of life." | **Supported** | NCI Dictionary of Cancer Terms, "survivor": https://www.cancer.gov/publications/dictionaries/cancer-terms/def/survivor (the definition text was fetched from the dictionary's JSON API, `https://webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/survivor`, because the /def/ page loads it with JavaScript) | "In cancer, a person is considered to be a survivor from the time of diagnosis until the end of life." |
| D2 | 2019 value about 16.9 M, labeled as survivors (not projected) | **Supported** | https://seer.cancer.gov/news/archived-news.html | "…from 16.9 million (January 1, 2019) to 22.1 million by January 1, 2030)." Note: this is a modeled estimate for Jan 1, 2019, not an observed count. |
| D3 | 2030 value about 22.2 M (projected) | **Supported (simplified)** | https://seer.cancer.gov/news/archived-news.html | Same passage: "22.1 million by January 1, 2030". The value read from the chart (about 22.2) is within reading error of 22.1. |
| D4 | 1975 value about 3.6 M | **Supported (simplified)** | https://cancercontrol.cancer.gov/ocs/statistics (alt text of NCI's 2022-data chart) | "an increase from 3.7 million in 1975". That is a newer data release, and the description's value is an eyeball estimate, so they agree only roughly. |
| D5 | 1986 ≈ 5.8 M, 1997 ≈ 8.7 M, 2008 ≈ 11.8 M | **Not found** | None | No allowed source fetched gives survivor counts for these years. |
| D6 | Legend: blue = "CANCER SURVIVORS", gold = "PROJECTED CANCER SURVIVORS", with the projection starting in 2019 | **Supported** (as a design choice) | SEER passage above | The 2019 estimate is the starting point of the 2030 projection. That fits gold starting at 2019. |
| D7 | X-axis markers evenly spaced although the last step is 10 years, not 11 | Visual problem (no source needed) | None | 1975→2030 uses 11-year steps and 2030→2040 is 10 years, all drawn the same width. This slightly distorts the slope of the last segment. |
| D8 | No 0 label on the y-axis | Visual problem (minor) | None | The baseline is not labeled. Readers may still read it as starting at zero. |
| D9 | In-image source lines cite IOM 2006 and de Moor et al. 2013 | Do not fit the data | See §5 | Neither citation can supply the 2019 or 2040 values. |

No garbled or misspelled text was reported in the description.

### 4. The "26.1 million by 2040" figure and the body text's "22.1 million by 2030"

- **Allowed source for 26.1 M:** the NCI Cancer Currents blog, "'Silver Tsunami' of Cancer Survivors" (2016), https://www.cancer.gov/news-events/cancer-currents-blog/2016/cancer-silver-tsunami: "from 15.5 million in 2016 to 26.1 million in 2040." That post reports Bluethmann, Mariotto & Rowland, *Cancer Epidemiol Biomarkers Prev* 2016 (PMID 27371756). The PubMed abstract says "The prevalent population is projected to grow to 26.1 million by 2040". PubMed classes that paper as an "Editorial", not a Review, so it is cited only to identify where the number comes from. The verdict rests on the cancer.gov text.
- **Source for the body's 22.1 M by 2030:** the SEER Archived News entry of June 11, 2019, https://seer.cancer.gov/news/archived-news.html: "from 16.9 million (January 1, 2019) to 22.1 million by January 1, 2030". That entry reports Miller et al., "Cancer treatment and survivorship statistics, 2019", *CA Cancer J Clin* (PMID 31184787). PubMed lists it as a "Journal Article", not a Review.
- **How they relate:** the two numbers come from **different model runs with different base years**. The 22.1 M figure is a 2019 ACS/NCI projection from a 16.9 M base in 2019. The 26.1 M figure is a 2016 NCI projection from a 15.5 M base in 2016. Together they are consistent: both describe growth, and 22.1 M in 2030 lies between 16.9 M and 26.1 M. The chart appears to join them, with the 2019 estimate (16.9 M) and 2030 projection (about 22.1 M) from Miller 2019 and the 2040 endpoint from Bluethmann 2016. Neither paper is cited in the image or the caption.
- **Both are out of date.** NCI's current pages give a newer series. https://www.cancer.gov/about-cancer/understanding/statistics says "As of January 2022, there were an estimated 18.1 million cancer survivors in the United States. The number of cancer survivors is projected to increase to 26 million by 2040." The OCS page (https://cancercontrol.cancer.gov/ocs/statistics) says "The number of cancer survivors in the United States is projected to grow to 22.4 million by 2035." The current NCI chart's alt text gives "2022 18.1 M, 2030 21.6 M, 2040 26.0 M". So the caption's 26.1 M is effectively the same as the current 26 M. The body's 22.1 M by 2030 is a little higher than the current 21.6 M. The authors may want to update the body text, or the caption and body, to one series and give it a year.

### 5. Do the chart's 2019 values fit its listed source citations?

**No.** The image cites:
1. Institute of Medicine & National Research Council (2006), *From Cancer Patient to Cancer Survivor: Lost in Transition*. A 2006 publication cannot contain a January 2019 estimate, and the chart presents its 2019 value as an estimate, not a projection. The report's text was not checked: it is not on NCBI Bookshelf (an E-utilities search of `db=books` found no match for the title), and its publisher's site is not an allowed source.
2. de Moor JS et al., *Cancer Epidemiol Biomarkers Prev* 2013 (PMID 23535024). The PubMed abstract, fetched via E-utilities, says: "Incidence and survival data from 1975-2007 were obtained… As of January 1, 2012, approximately 13.7 million cancer survivors were living in the United States with prevalence projected to approach 18 million by 2022." This paper uses data only through 2007. Its 2019 value would be an interpolated projection, while the chart marks 2019 with the navy (non-projected) marker. It also says nothing about 2030 or 2040. PubMed lists it as a "Journal Article" (not a Review), so it is used here only to describe what the cited source contains.

The chart's 2019 value (about 16.9 M) matches **Miller et al. 2019** (via SEER: "16.9 million (January 1, 2019)"), and its 2040 value matches **Bluethmann et al. 2016**. Neither is cited. The in-image citations look like they were carried over from an earlier version of the graphic. The inventory's point that the textbook credit is generic stands, and it should probably name the cancer.gov infographic page and the Miller 2019 and Bluethmann 2016 data sources.

### 6. Image file check

| Check | Result |
|---|---|
| Inventory path | `/images/37-1.jpg` → `public/images/37-1.jpg` |
| File in `images/` | `images/37-1.jpg` (the only file) |
| Name and extension match | **Yes.** Same name and the same lowercase `.jpg` extension |
| Size and format | 75,397 bytes, JPEG, 835×654, the same as the inventory |
| Provenance | Byte-identical (SHA-1 match) to NCI's `cgov_infographic/2020-08/number-of-us-cancer-survivors-chart.jpg` on cancer.gov |

### 7. Chapter-level notes (from the inventory)

- The chapter has one figure, 37.1.1, in `1_Introduction.mdx` lines 13–17. There are no numbering gaps, duplicate numbers, broken references, duplicate captions or orphan images.
- **The body text never cites the figure.** The inventory suggests adding "(Figure 37.1.1)" after the survivor-count sentence in paragraph 1.
- **The caption and body give different projections:** the body has "more than 22.1 million by January 1, 2030" and the caption has "26.1 million by 2040". These are reconciled in §4.
- **The source credit is generic:** "National Cancer Institute (NCI). Public domain." names no page or year.
- **Style point:** the caption repeats its title ("…in the United States:" after the bold title).
- **Git history:** no figure was ever lost (including merges `dba47eb` and `d69fbd8`). The only removals were renumbering, from `Figure 37.1` to `Figure 37.1.1`. `origin/development` has the same figure block, and its text edit `b248959` (global survivor count, line 7) does not touch the figure.

---

## Method limits

**Models.** Every step in this report was run by **Claude Opus 5.5 (`claude-opus-5-5`)**: reading the inputs, comparing claims, fetching pages, searching, comparing hashes, choosing verdicts and writing the report. No subagents were used. The blind description says it was written by Claude Opus 5.5 (`claude-opus-5-5`). The inventory does not say which model or person wrote it.

**What was not done.** The image was not viewed in this step. The comparison relies on the blind description, and on the image being byte-identical to the cancer.gov original. Chart values in the description are eyeball estimates, so §3 compares them only roughly. PubMed items used here are all "Journal Article" or "Editorial", not Reviews. They are cited only to show where numbers come from or what a cited source contains, never as the basis for a verdict. No PubMed *review* containing these figures was fetched.

**Access log** (all fetches done with `curl` as raw HTML, JSON, XML or image files, then converted to text by a local script; times are 2026-12-17):

| # | Item | Type | Result |
|---|---|---|---|
| 1 | https://cancercontrol.cancer.gov/ocs/statistics | Fetch | 200; used |
| 2 | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/survivor | Fetch | 200, but the definition loads via JavaScript, so the text is not in the HTML |
| 3 | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/survivorship | Fetch | 200, same JavaScript-only page shell; not used |
| 4 | https://www.cancer.gov/about-cancer/coping/survivorship | Fetch | 200; only a blurb found ("Learn why the number of cancer survivors is increasing") |
| 5 | https://apis.cancer.gov/glossary/v1/Terms/… (3 queries: survivor, survivorship, search) | Query | **Unreachable:** "Could not resolve host" |
| 6 | https://webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/survivor | Query | 200 JSON; used for D1 |
| 7 | WebSearch: `"26.1 million" cancer survivors 2040` (limited to cancer.gov, ncbi.nlm.nih.gov) | Search | Candidate URLs only |
| 8 | WebSearch: `"26 million" cancer survivors 2040 projected review` (same domains) | Search | Candidate URLs only |
| 9 | https://www.cancer.gov/number-of-us-cancer-survivors-infographic | Fetch | 200; used |
| 10 | https://www.cancer.gov/news-events/cancer-currents-blog/2016/cancer-silver-tsunami | Fetch | 200; used |
| 11 | https://visualsonline.cancer.gov/details.cfm?imageid=12595 | Fetch | **Unreachable:** "Could not resolve host" |
| 12 | https://www.cancer.gov/about-cancer/understanding/statistics | Fetch | 200; used |
| 13 | https://www.cancer.gov/about-cancer/coping/survivorship/cancer-survivorship-did-you-know | Fetch | 200; a video page with only a blurb as text; not used |
| 14 | https://cancercontrol.cancer.gov/sites/default/files/2022-08/NCI_DCCPS_OCS_Fact_Sheet.pdf | Fetch | 200 PDF, but **could not be read** (no `pdftotext` or `pypdf` installed); not used |
| 15 | https://www.cancer.gov/sites/www/files/styles/cgov_enlarged/public/cgov_infographic/2020-08/number-of-us-cancer-survivors-chart.jpg | Fetch (image) | 200; a re-encoded copy (different hash) |
| 16 | https://www.cancer.gov/sites/www/files/cgov_infographic/2020-08/number-of-us-cancer-survivors-chart.jpg | Fetch (image) | 200; SHA-1 identical to `images/37-1.jpg` |
| 17 | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=23535024,27371756,39002121,31184787,35736631 | Query (PubMed XML) | 200; publication types and abstracts read. None is a Review |
| 18 | WebSearch: `"16.9 million" cancer survivors 2019 "22.1 million" 2030` (same domains) | Search | Candidate URLs only |
| 19 | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=books (2 queries for the IOM report title) | Query (NCBI Bookshelf) | 200; quoted title "not found"; IOM report not on Bookshelf |
| 20 | https://seer.cancer.gov/news/archived-news.html | Fetch | 200; used |
| 21 | https://www.cancer.gov/policies/copyright-reuse | Fetch | 200; used |

**Not reached or not used:** apis.cancer.gov and visualsonline.cancer.gov did not resolve (DNS). The OCS fact sheet PDF could not be converted to text. The IOM 2006 report was not checked: it is not on NCBI Bookshelf, and the National Academies Press site is not an allowed source. Search-result summaries were never used as evidence. Every verdict above rests on text fetched from the URLs in this log.
