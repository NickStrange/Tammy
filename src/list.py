import os
import csv


arr =os.listdir('../data')
print(arr)
arr_dict = [{'name':entry} for entry in arr]

fields=['name']
with open('../results/list.csv', 'w') as out:
    writer = csv.DictWriter(out, fieldnames=fields)
    writer.writeheader()
    writer.writerows(arr_dict)

