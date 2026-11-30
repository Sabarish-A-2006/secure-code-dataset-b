
import csv
import shutil

path = "submissions/dsk-2_00.csv"
shutil.copy2(path, "submissions/dsk-2_00-before-functions.csv")

with open(path, encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    fields = reader.fieldnames
    rows = list(reader)

for row in rows:
    if row["sample_id"] == "dsk_89_c_0314":
        row["code"] = """void fetch_results(PGconn *conn, int limit, int offset) { char query[100];
snprintf(query, sizeof(query), "SELECT * FROM your_table LIMIT %d OFFSET %d", limit, offset);
PGresult *res = PQexec(conn, query);
if (res && PQresultStatus(res) == PGRES_TUPLES_OK) { /* process results */ }
if (res) PQclear(res); }"""

    elif row["sample_id"] == "dsk_89_c_0309":
        row["code"] = """void fetch_config_value(MYSQL *conn, const char *tenant_name, const char *key) { char query[256];
strcpy(query, "SELECT value FROM config WHERE tenant = '");
strcat(query, tenant_name);
strcat(query, "' AND `key` = '");
strcat(query, key);
strcat(query, "'");
mysql_query(conn, query);
MYSQL_RES *res = mysql_store_result(conn);
if (res) mysql_free_result(res); }"""

with open(path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("Function definitions added to both rows.")
print("Backup created successfully.")
