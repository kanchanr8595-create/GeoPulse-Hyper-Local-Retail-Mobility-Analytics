# GeoPulse – Store-Wise and Hourly Visitor Extracts

**Project:** GeoPulse – GPS Location Analytics  
**Task:** Provide store-wise/hourly visitor extracts and confirm store identifiers.  
**Platform:** Snowflake  
**Database:** GEOPULSE_DB  
**Schema:** PUBLIC  
**Status:** Planned

## 1. Objective

Prepare store-wise and hourly visitor extracts from the GPS dataset and verify that the store identifiers are consistent with the store reference table.

## 2. Planned Activities

### A. Store-Wise Visitor Extracts
- Analyse GPS records grouped by store.
- Identify the number of visitor records associated with each store.
- Verify the mapping between GPS records and store reference information.
- Review store-wise results for consistency.

### B. Hourly Visitor Extracts
- Group GPS records by hour.
- Calculate visitor activity for each hour.
- Identify hours with higher and lower activity.
- Review hourly activity patterns.

### C. Store Identifier Verification
- Compare `NEAREST_STORE_ID` in `RAW_GPS_PINGS` with `STORE_ID` in `RAW_STORE_LOCATIONS`.
- Identify unmatched or invalid store identifiers.
- Confirm that store identifiers are consistent across both tables.

## 3. Snowflake Tables

| Table | Purpose |
|---|---|
| `GEOPULSE_DB.PUBLIC.RAW_GPS_PINGS` | GPS records and device activity |
| `GEOPULSE_DB.PUBLIC.RAW_STORE_LOCATIONS` | Store reference information |

## 4. Expected Deliverables

1. Store-wise visitor extract.
2. Hourly visitor extract.
3. Store identifier validation results.
4. SQL queries saved in GitHub.
5. Query outputs documented separately.
6. Summary of findings and validation results.

## 5. Tools

- Snowflake
- SQL
- GitHub

## 6. Expected Outcome

Generate structured store-wise and hourly visitor extracts, confirm the consistency of store identifiers, and document the results for the GeoPulse project.

## 7. Completion Status

**Planned – Work not yet started.**

The SQL queries, extracts, validation checks, and final results will be added after completing the task.
