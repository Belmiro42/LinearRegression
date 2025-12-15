import pickle
import os

os.system('cls' if os.name == 'nt' else 'clear')

file = open('theti.json', 'rb')
theti = pickle.load(file)
theta0 = theti["theta0"]
theta1 = theti["theta1"]
price_std = theti["price_std"]
price_mean = theti["price_mean"]
mileage_std = theti["mileage_std"]
mileage_mean = theti["mileage_mean"]

while (True):
    mileage = input("What's the mileage?:   ")
    try:
        mileage = int(mileage)
    except:
        print("Int Please")
        continue
    correct = input(f"Is ***{mileage}*** correct?\nPress ***n*** and ***enter*** for no and any other input for yes.")
    if (correct != "n"):
        break

B = (price_std / mileage_std) * theta1
A = price_mean + price_std * theta0 - B * mileage_mean

prediction = A + B * mileage
print(f"Prediction = {prediction}")