import requests
import seaborn as sns 
import matplotlib.pyplot as plt

API_key ="b58cfce045ba3c6694037b9b4ccfef5a"
cities = ["Agra", "Delhi", "Mumbai", "Chennai", "Kolkata"]
data = []

for city_name in cities:
    url =f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_key}&units=metric"
    response = requests.get(url)
    if response.status_code ==200:
        result = response.json()
        weather = {
            "city":city_name,"Temperature": result["main"]["temp"],"Humidity(%)": result["main"]["humidity"],
            "Weather": result["weather"][0]["main"]
        }
        data.append(weather)
    else:
        print(f"Failed fetch dqata{city_name}")


cities = [d["city"]for d in data]
temps  =[d["Temperature"]for d in data]
humidity =[d["Humidity(%)"]for d in data]

sns.set(style="whitegrid")
plt.figure(figsize=(10,5))
sns.barplot(x = cities,y= temps,palette="coolwarm",legend= False)
plt.title("t between c")
plt.xlabel("city")
plt.ylabel("Temperature")
plt.tight_layout()
plt.show()

plt.figure(figsize=(10,5))
sns.barplot(x = cities,y = humidity,palette="Blues")
plt.title("h between c")
plt.xlabel("city")
plt.ylabel("Humidity(%)")
plt.tight_layout()
plt.show()


conditions = {}
for d in data:
    cond = d["weather"]
    conditions[cond] = conditions.get(cond,0) +1


plt.figure(figsize=(6,6))
plt.pie(conditions.values(),labels =conditions.keys(),autopct="%1.1f%%",startangle=90)
plt.title("weather conditon")
plt("show")