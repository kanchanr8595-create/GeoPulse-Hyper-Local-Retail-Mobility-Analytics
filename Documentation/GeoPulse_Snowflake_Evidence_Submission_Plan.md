# GeoPulse – Snowflake Loading and Query Evidence

## 1. Objective

To verify successful data loading in Snowflake, validate source table structures, execute SQL verification queries and collect evidence for the GeoPulse GPS Location Analytics project.

## 2. Snowflake Environment

- Database: `GEOPULSE_DB`
- Schema: `PUBLIC`
- GPS table: `RAW_GPS_PINGS`
- Store reference table: `RAW_STORE_LOCATIONS`

## 3. Data Loading Verification

Both source datasets were successfully loaded into Snowflake.

| Source Table | Records Loaded | Loading Status |
|---|---:|---|
| RAW_GPS_PINGS | 500 | Loaded |
| RAW_STORE_LOCATIONS | 3 | Loaded |

Snowflake loading history confirmed that the parsed and reported row counts matched for both datasets. No loading error messages were reported.

## 4. Table Structure Verification

Used Snowflake `DESC TABLE` commands to inspect the source table structures.

| Table | Verified Columns |
|---|---:|
| RAW_GPS_PINGS | 15 |
| RAW_STORE_LOCATIONS | 6 |

The GPS table contains fields for ping identifiers, device identifiers, GPS coordinates, timestamps, activity information, movement mode and nearest-store mapping.

The store reference table contains store identifiers, store names, store status, coordinates and catchment radius.

## 5. SQL Query Validation Results

Executed SQL queries to verify record counts, unique identifiers and missing values.

| Validation | GPS Table | Store Table |
|---|---:|---:|
| Total Records | 500 | 3 |
| Unique Identifiers | 500 | 3 |
| Duplicate Identifiers | 0 | 0 |
| Missing Identifiers | 0 | 0 |

The results confirmed that both source tables contain the expected number of records without duplicate or missing key identifiers.

## 6. GPS-to-Store Mapping Verification

Performed a SQL LEFT JOIN between the GPS table and store reference table using `NEAREST_STORE_ID` and `STORE_ID`.

| Store ID | Store Name | GPS Records |
|---|---|---:|
| CANDIDATE_B | Golf Course Road Candidate | 101 |
| STORE_A | Cyber Hub Coffee | 214 |
| STORE_C | Sector 29 Coffee | 185 |
| **Total** | | **500** |

All 500 GPS records were accounted for across the three store locations.

An additional unmatched Store ID check returned 0 records, confirming that all GPS store identifiers matched the reference table.

## 7. Key Findings

- Both datasets were successfully loaded into Snowflake.
- GPS source table contains 500 records and 15 columns.
- Store reference table contains 3 records and 6 columns.
- No duplicate GPS Ping IDs or Store IDs were found.
- No missing GPS Ping IDs or Store IDs were found.
- All GPS records were accounted for in the store mapping results.
- No unmatched store identifiers were found.
- Snowflake loading history showed no reported loading errors.

## 8. Tools and Technologies

- Snowflake
- SQL
- GitHub

## 9. Evidence Collection

The following evidence is associated with this task:

- GPS dataset loading history.
- Store reference dataset loading history.
- GPS source table structure.
- Store reference table structure.
- Source table record-count queries.
- Duplicate and missing identifier validation.
- GPS-to-store mapping query results.
- Unmatched store identifier validation.

## 10. Conclusion

The Snowflake loading and query verification activities confirmed that both GeoPulse source datasets were successfully loaded and passed the completed validation checks. The table structures, record counts, identifier uniqueness and GPS-to-store mapping were verified using SQL.

These checks establish a consistent and validated source-data foundation for the next stage of GeoPulse GPS location analytics.
