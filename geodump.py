import sqlite3
import json

conn = sqlite3.connect('geodata.sqlite')
cur = conn.cursor()

sqlstr = "SELECT address, geodata FROM Locations"
fout = open('where.js', 'w')
fout.write("myData = [\n")

count = 0

for row in cur.execute(sqlstr):
    js = json.loads(row[1])
    name = js["features"][0]["properties"]["display_name"]
    coordinates = js["features"][0]["geometry"]["coordinates"]
    longitude = coordinates[0]
    latitude = coordinates[1]
    js_data = [latitude, longitude, name]
   
    fout.write(json.dumps(js_data) + ",\n")
    count = count + 1
fout.write("];\n")
fout.close()
conn.close()

print(f"Successfully wrote {count} lines to where.js")