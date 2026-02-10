import pickle

data  = {'name':'Alice','Score':95}

with open('savefile.pkl','wb') as f:
    pickle.dump(data,f)

    with open('savefile.pkl','rb') as f:
        loaded_data = pickle.load(f)

print(loaded_data)