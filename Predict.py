import pickle
import os

os.system('cls' if os.name == 'nt' else 'clear')

file = open('theti.json', 'rb')
theti = pickle.load(file)
theta0 = theti["theta0"]
theta1 = theti["theta1"]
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

prediction = theta0 + theta1 * mileage
print(f"Prediction = {prediction}")