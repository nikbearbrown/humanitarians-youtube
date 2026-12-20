# Narration — What Is a Data Adapter?

## B00 — OPEN

Two systems can contain related information and still be unable to communicate. One may say follower count, another may say followers, and a third may omit the field entirely. A data adapter translates between those shapes.

## B01 — SCHEMAS

A schema describes how data is organized: field names, types, required values, and nesting. When a source schema and a destination schema differ, copying the file directly can produce missing fields, incorrect types, or silent mistakes.

## B02 — TRANSLATION

An adapter sits between them. It reads the source, recognizes approved field aliases, converts types, calculates required derived values, and writes a record in the destination format.

## B03 — EXAMPLE

In the Madison and VeriScope workflow, post exports provide likes and comments, while separate account metadata provides followers, biography, and privacy information. The adapter combines them into one score-ready account record.

## B04 — MISSING DATA

Defaults require caution. A missing follower count is not necessarily zero, and an absent privacy field is not automatically false. Good adapters distinguish missing, invalid, and genuinely empty values whenever that difference affects the decision.

## B05 — TESTING

A focused adapter test uses a small known input and checks the exact output. It can verify field mapping, type conversion, and calculations such as average engagement without calling the full downstream system.

## B06 — BOUNDARY

Passing that test does not prove the entire pipeline works. Integration tests must still confirm that the destination accepts the record, while privacy, authorization, and real-world data quality require separate review.

## B07 — CLOSE

A good data adapter is more than glue code. It is a documented, testable contract between systems: what came in, how it changed, what was missing, and what went out. I’m Karishma, with Humanitarians AI.
