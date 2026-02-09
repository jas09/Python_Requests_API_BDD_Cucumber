from Utilities.configurations import *

conn = getDBConnection()
cursor = conn.cursor()
cursor.execute('select * from CustomerInfo;')
rows = cursor.fetchall()
print(rows)
summation = 0
for row in rows:
    summation = summation + row[2]
print(summation)

query = "INSERT INTO CustomerInfo (CourseName,PurchasedDate,Amount,Location) VALUES(%s,%s,%s,%s)"
data = ("Java Script","2025-11-24","99","Hyderabad")
cursor.execute(query,data)
conn.commit()
conn.close()