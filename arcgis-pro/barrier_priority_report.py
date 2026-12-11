
import arcpy, csv, collections

barriers = arcpy.GetParameterAsText(0)
county = arcpy.GetParameterAsText(1) or "All"
out_csv = arcpy.GetParameterAsText(2)
top_n = int(arcpy.GetParameterAsText(3) or 10)

where = None if county == "All" else f"County = '{county}'"
fields = ["Site_Num", "Stream_Name", "Route", "County", "Priority",
          "Correction_Status", "Incremental_Gain_Mi", "PI_Total"]
rows = [list(r) for r in arcpy.da.SearchCursor(barriers, fields, where)]

arcpy.AddMessage(f"{len(rows)} barriers in {county}")
counts = collections.Counter(r[4] for r in rows)
for p in ("High", "Medium", "Standard"):
    arcpy.AddMessage(f"  {p}: {counts.get(p, 0)}")

order = {"High": 0, "Medium": 1, "Standard": 2}
rows.sort(key=lambda r: (order.get(r[4], 3), -(r[6] or 0)))

with open(out_csv, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Rank"] + fields)
    for i, r in enumerate(rows[:top_n], 1):
        writer.writerow([i] + r)

arcpy.AddMessage(f"Saved the top {min(top_n, len(rows))} barriers to {out_csv}")
