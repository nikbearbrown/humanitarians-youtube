# Narration — Connecting Madison Exports to VeriScope

## B00 — OPEN

Hi, I’m Karishma. This week, I connected two parts of the Madison project by building an export adapter for VeriScope. It turns authorized Madison data into a structured account record that the VeriScope scoring service can understand.

## B01 — THE MISMATCH

The two systems do not begin with the same data shape. Madison’s post export contains engagement information, while VeriScope also expects account fields such as followers, following, biography length, privacy status, and profile-picture availability.

## B02 — TWO INPUTS

The connector therefore combines two inputs: a CSV or Excel post export and a separate JSON file containing authorized account metadata. Keeping those sources explicit prevents the code from pretending the post spreadsheet contains fields it does not have.

## B03 — FIELD MAPPING

The adapter recognizes several common names for the same field, such as followers or follower count. It normalizes nonnegative account counts and derives values including username length, username digits, biography length, sampled-post count, and average likes and comments.

## B04 — OUTPUT

It then writes one JSON record in the shape expected by VeriScope’s score endpoint. This removes repetitive manual reformatting and gives the research workflow a consistent handoff between collection and review.

## B05 — TEST

I added a focused unit test for the mapping and engagement calculations. That test passes. A repository-wide test collection is still blocked by optional dependencies in older scraper modules, so this result verifies the connector—not every component in the repository.

## B06 — BOUNDARY

This is not live Instagram access, and it does not make the prototype production-ready. Missing account metadata may currently fall back to defaults, so real use still requires schema validation, approved data handling, and careful treatment of missing values.

## B07 — NEXT

Next, I would add stronger input validation and representative fixture files, then run the converted record through the local API and compare the result with a manually prepared example.

## B08 — CLOSE

The key progress is a reproducible bridge: authorized export, explicit account metadata, normalized record, and testable output. I’m Karishma, with Humanitarians AI.
