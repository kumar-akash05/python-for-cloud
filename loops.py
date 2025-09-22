list_of_cloud = ["AWS","GCP","Azure","utho","oracle","alibaba"]

#print(list_of_cloud)

list_of_cloud.append("digital ocean")
#print(list_of_cloud)
list_of_cloud.append("IBM")


list_of_cloud.insert(2,"heroku")
print(list_of_cloud)


list_of_cloud.insert(0,"hello cloud")
print(list_of_cloud)
print(len(list_of_cloud))

for cloud in list_of_cloud:
    print("-_-")
    print(cloud)

for i in range(0,10):
    print(i)
