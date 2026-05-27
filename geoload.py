import sqlite3
import urllib.request, urllib.parse, urllib.error
import ssl 
import json

SERVICE_URL = 'https://py4e-data.dr-chuck.net/opengeo?'
# Ignore SSL/TLS certificate errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

conn = sqlite3.connect('geodata.sqlite')
cur = conn.cursor()


cur.execute("CREATE TABLE IF NOT EXISTS Locations(address TEXT, geodata TEXT)")

fhandle = open('where.data')
for line in fhandle:
    my_addr = line.strip()
    if len(my_addr) < 1: 
        continue
    
    cur.execute("SELECT geodata FROM Locations WHERE address = ?", (my_addr,))
    existing_data = cur.fetchone()

    if existing_data is not None:
        print("Found", my_addr)
    else:
        parms = dict()
        parms['q'] = my_addr
        url = SERVICE_URL + urllib.parse.urlencode(parms)
        print("Retrieving", url)
        uh = urllib.request.urlopen(url, context=ctx)
        data = uh.read().decode()    
                
        try:
            js = json.loads(data)
        except json.JSONDecodeError:
            js = None
        if not js or 'features' not in js:
            print("====Download error Features not available=======")
            print(data)
            continue

        if len(js['features']) == 0:
            print("Features not available") 
            continue 
        
        cur.execute("INSERT INTO Locations (address, geodata) VALUES (?, ?)", (my_addr, data))
        conn.commit()
        print("Saved", my_addr)
fhandle.close()
conn.close()        


