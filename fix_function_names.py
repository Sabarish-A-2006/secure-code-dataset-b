
import csv
import shutil

path = "submissions/dsk-2_00.csv"

shutil.copy2(path, "submissions/dsk-2_00-before-name-fix.csv")

with open(path, encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    fields = reader.fieldnames
    rows = list(reader)

for row in rows:

    if row["sample_id"] == "dsk_89_c_0314":

        body = row["fixed_code"].strip()

        row["fixed_code"] = (
            "void fetch_results(PGconn *conn, int limit, int offset) {\n"
            + body
            + "\n}"
        )

    elif row["sample_id"] == "dsk_89_c_0309":

        body = row["fixed_code"].strip()

        row["fixed_code"] = (
            "void fetch_config_value(MYSQL *conn, const char *tenant_name, "
            "const char *key) {\n"
            + body
            + "\n}"
        )

with open(path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("Both fixed_code function names corrected!")
