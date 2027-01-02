with open("filewatch.log") as f:
    log = f.read()

added = log.count("ADDED")
modified = log.count("MODIFIED")
deleted = log.count("DELETED")

html = f"""
<html><body>
<h1>FileWatch Dashboard</h1>
<p>Added: {added}</p>
<p>Modified: {modified}</p>
<p>Deleted: {deleted}</p>
</body></html>
"""

with open("dashboard.html", "w") as f:
    f.write(html)

with open("report.txt", "w") as f:
    f.write("FileWatch Report\n")
    f.write(f"Added: {added}\n")
    f.write(f"Modified: {modified}\n")
    f.write(f"Deleted: {deleted}\n")

print("Dashboard and report created")