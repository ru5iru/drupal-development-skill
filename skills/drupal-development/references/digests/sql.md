# SQL digest

This is a condensed quick reference of the bundled SQL standards, not a substitute for them. Open the linked full file when a rule has nuance, when reviewing for standards compliance, or when this digest does not cover the case. The source mixes Drupal 6/7-era examples with newer Drupal 8/9 guidance; see the last section.

## Reserved Words

Source: [conventions.md](../standards/docs/sql/conventions.md), section "Reserved Words".

- Drupal 8 and 9: all identifiers in an SQL query should be quoted.
- Table names are quoted with curly brackets: `{table_name}`.
- All other identifiers (such as columns) are quoted with square brackets: `[column_name]`.
- Drupal 7: do not use (ANSI) SQL, MySQL, PostgreSQL, MS SQL Server, etc. reserved words as column or table names, even if it works on your (MySQL) installation, because it may fail on other databases.
- The source says UID is a problem in the Oracle context, and lists commonly misused keywords: `TIMESTAMP, TYPE, TYPES, MODULE, DATA, DATE, TIME, ...`
- The page links per-vendor reserved-word lists (MySQL, PostgreSQL, Oracle, MS SQL Server, DB2) and the bundled list in keywords.md.

## List of SQL reserved words

Source: [keywords.md](../standards/docs/sql/keywords.md), section "List of SQL reserved words".

- keywords.md is a lookup table of 826 reserved words (846 lines), a combination of ANSI SQL 92/99/2003, MySQL 3.23 to 8.x, PostgreSQL 8.1, MS SQL Server 2000, MS ODBC and Oracle 10.2 lists.
- Never read it in full. Search it with grep: `grep -in -w "<word>" references/standards/docs/sql/keywords.md`
- Entries are numbered list lines (`N.  WORD`). The source itself says more sources could be added, so absence from the list is not proof that a word is safe.

## Capitalization and user-supplied data

Source: [conventions.md](../standards/docs/sql/conventions.md), section "Capitalization and user-supplied data".

- Make SQL reserved words UPPERCASE. "This is not a suggestion." The source says Drupal db abstraction commands will fail if this is not followed.
- Make column and constraint names lowercase.
- Enclose each table name with `{}` (this allows Drupal to prefix table names).
- Variable arguments (often user-supplied) should be moved out of the query body and passed as separate parameters to `db_query()`, `db_query_range()`, `db_query_temporary()`, etc. This ensures proper escaping and prevents SQL injection.
- The query body should contain placeholders giving the type of each argument (`%d|%s|%|%f|%b`); they are replaced in order of appearance.
- Placeholders: `%d` integers, `%f` floats, `%s` strings (enclose in single quotes), `%b` binary data (do not enclose in single quotes), `%` is replaced with `%`.
- Literal (constant) arguments can either be included in the query body or handled the same way as variable arguments.
- Any string literal or `%s` placeholder must be enclosed in single quotes (`'`). Never use double quotes.
- As of Drupal 6.x, table definitions and constraints (primary keys, unique keys, indexes) should always be handled by the Schema API, which solves cross-database compatibility automatically.

## Naming

Source: [conventions.md](../standards/docs/sql/conventions.md), section "Naming".

- Use singular nouns for table names, since they describe the entity the table represents (Drupal 6.x mixed singular and plural; this changed in Drupal 7.x).
- It is good practice to prefix table names with the module name to prevent namespace conflicts.
- Name every constraint (primary, foreign, unique keys) yourself; otherwise system-generated names appear in error messages. The source's example is an unnamed `KEY (mid)` that dumped as `KEY mid (mid)` and caused a syntax error.
- Index names should begin with the name of the table they depend on, e.g. `INDEX users_sid_idx`.
- As of Drupal 6.x, table definitions and constraints should always be handled by the Schema API.

## Configure your Database server for standard compliance

Source: [conventions.md](../standards/docs/sql/conventions.md), section "Configure your Database server for standard compliance".

- Developers are encouraged to run the database server in its most standard-compliant mode to avoid sloppy coding and compatibility problems.
- MySQL: enable ANSI and Strict mode. The page has no entries for other servers (it asks readers to extend the list).

## References

Source: [conventions.md](../standards/docs/sql/conventions.md), section "References".

- Only two external book/web references (Joe Celko, RDBMS naming conventions); no rules.

## Indentation

Source: [conventions.md](../standards/docs/sql/conventions.md), section "Indentation".

- Drupal has no standard method for indenting or formatting longer multi-line SQL queries.
- The page shows competing strategies (a multi-line string inside `db_query()`, concatenated `. " ..."` lines, and a "rivers" plus HEREDOC idea). Do not treat any of them as required.
- The page ends with an unfinished HEREDOC example (`$sql = <<`); do not copy it.

## Avoid "SELECT * FROM ..."

Source: [select-from.md](../standards/docs/sql/select-from.md), section "Avoid "SELECT * FROM ..."".

- In versions prior to Drupal 7, `SELECT * FROM {node}` can bypass Node Access and show private content to unprivileged users. Queries that generate lists of nodes should avoid SELECT * "in all cases"; use `SELECT nid, ...`.
- Avoid SELECT * in general: it is less self-documenting than listing fields and very slightly slower.
- SELECT * "should be used in only two cases": (1) the table's fields are dynamic and not known at development time (extremely rare, generally bad practice anyway); (2) the list of fields to select is prohibitively long.

## Legacy and version cautions

- The conventions page mixes generations: `%d`/`%s` placeholder and `db_query()` examples (Drupal 6/7) coexist with newer Drupal 8/9 identifier quoting; use the installed database abstraction and supported parameter binding, and never assemble user values into SQL.
- Use the Schema API for schema changes, as the source specifies; preserve entity/node access behavior.
- The reserved-word list is a combined historical reference, not exhaustive for every installed database version; all 826 entries are retained.
- The unfinished HEREDOC fragment at the end of conventions.md is a source defect, not valid PHP/SQL.
- Do not assert that selecting explicit columns alone implements access control; the Node Access remark applies to pre-Drupal 7 versions.
- Treat the external links on both pages as citations, not bundled content. See [compatibility.md](../compatibility.md).
