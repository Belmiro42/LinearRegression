import pickle
data = {'theta0': 0, 'theta1': 0, "ready": "no"}
file = open('theti.json', 'wb')
pickle.dump(data, file)
file.close()