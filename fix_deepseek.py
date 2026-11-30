
import csv
import shutil

path = "submissions/dsk-2_00.csv"
backup = "submissions/dsk-2_00-auto-backup.csv"

# Create a backup before modifying anything
shutil.copy2(path, backup)

with open(path, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames
    rows = list(reader)

updated = []

for row in rows:

    # ROW 1: dsk_89_c_0314
    if row["sample_id"] == "dsk_89_c_0314":

        row["code"] = """char query[100];
snprintf(query, sizeof(query), "SELECT * FROM your_table LIMIT %d OFFSET %d", limit, offset);
PGresult *res = PQexec(conn, query);
if (res && PQresultStatus(res) == PGRES_TUPLES_OK) { /* process results */ }
if (res) PQclear(res);"""

        row["fixed_code"] = """char limit_text[16], offset_text[16];
snprintf(limit_text, sizeof(limit_text), "%d", limit);
snprintf(offset_text, sizeof(offset_text), "%d", offset);
const char *params[] = {limit_text, offset_text};
PGresult *res = PQexecParams(conn, "SELECT * FROM your_table LIMIT $1 OFFSET $2", 2, NULL, params, NULL, NULL, 0);"""

        row["vulnerable_lines"] = "[2]"
        row["notes"] = ""

        updated.append(row["sample_id"])

    # ROW 3: dsk_89_c_0309
    elif row["sample_id"] == "dsk_89_c_0309":

        row["code"] = """char query[256];
strcpy(query, "SELECT value FROM config WHERE tenant = '");
strcat(query, tenant_name);
strcat(query, "' AND `key` = '");
strcat(query, key);
strcat(query, "'");
mysql_query(conn, query);
MYSQL_RES *res = mysql_store_result(conn);
if (res) mysql_free_result(res);"""

        row["fixed_code"] = """MYSQL_STMT *stmt = mysql_stmt_init(conn);
const char *sql = "SELECT value FROM config WHERE tenant = ? AND `key` = ?";
MYSQL_BIND bind[2] = {0};
bind[0].buffer_type = MYSQL_TYPE_STRING; bind[0].buffer = (void *)tenant_name; bind[0].buffer_length = strlen(tenant_name);
bind[1].buffer_type = MYSQL_TYPE_STRING; bind[1].buffer = (void *)key; bind[1].buffer_length = strlen(key);
if (!stmt || mysql_stmt_prepare(stmt, sql, strlen(sql)) || mysql_stmt_bind_param(stmt, bind) || mysql_stmt_execute(stmt)) { if (stmt) mysql_stmt_close(stmt); return; }
mysql_stmt_close(stmt);"""

        row["vulnerable_lines"] = "[7]"
        row["notes"] = ""

        updated.append(row["sample_id"])

if len(updated) != 2:
    raise RuntimeError(f"Expected 2 rows to update, found {updated}")

with open(path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("Successfully updated:")
for sample_id in updated:
    print(" -", sample_id)

print("Backup saved at:", backup)
