import tensorflow as tf
import numpy as np
from datetime import datetime
from tensorflow import keras
from tensorflow.keras import layers
from sklearn.model_selection import train_test_split
from pr_lengths import protocol_length as prl

def train_NN(X, y, depth, width, dropout):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=50)
   
    inputs = keras.Input(shape=(9,))
    nodes = keras.layers.Dense(width, activation='relu')(inputs)
    nodes = layers.Dropout(dropout)(nodes)
    for D in range(int(depth-1)):
        nodes = layers.Dense(width, activation='relu')(nodes)
        nodes = layers.Dropout(dropout)(nodes)
        continue
    outputs = layers.Dense(3)(nodes)

    model = keras.Model(inputs=inputs, outputs=outputs)
    model.compile(optimizer='adam', loss='mean_absolute_percentage_error')
    model.fit(X_train, y_train, epochs=2500, batch_size=2000, validation_data=(X_test, y_test), verbose=0)
    
    test_loss = model.evaluate(X_test, y_test)
    return test_loss, model

PRlen = 80000

pwd = '.'

cell_P = np.empty((10000,9))
for x in range(10000):
    cell_P[x] = np.load(f'./params/params_{x}.npy')[:9]

for PRX in range(100):
    dat_in = np.load(f'./DR_results/PRX_{PRX}_results.npy')
    X = dat_in[:,:9]
    y = dat_in[:,15:]
    del(dat_in)
    dat_out = np.empty((10000,18))

    depth = 6
    width = 236

    loss, model = train_NN(X, y, depth, width, 0.025)

    #predicts output from remaining 5000 cell Ps, and combines with training data to create full resutls
    DRpred = model.predict(cell_P[5000:])
    dat_out[:,:9] = cell_P
    dat_out[:,9:15] = np.loadtxt('./DR_sim_results/PRparams.txt')[PRX]
    dat_out[:2500,15:] = y
    dat_out[2500:,15:] = DRpred
    np.save(f'./DR_aNN_results/PRX_{PRX}_full.npy', dat_out)
    print(f"Completed PRX {PRX} - Test Loss: {loss:.1f}")

    continue





