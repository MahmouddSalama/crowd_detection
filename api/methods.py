from tensorflow.keras.optimizers import Adam
from tensorflow.keras.layers import Dense, Dropout, BatchNormalization
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
import pandas as pd
import numpy as np
import joblib
import tensorflow as tf

le_crowd_type=joblib.load('weights\le_crowd_type.pkl')
preprocessor=joblib.load("weights\crowd_type_model_preprocessor.pkl")
label_encoders=joblib.load("weights\label_encoders.pkl")

def load_crowded_model():
    crowded_model=tf.keras.models.load_model('weights\crowded_model_model.h5')
    return crowded_model

def load_crowd_type_model ():
    crowd_type_model=tf.keras.models.load_model('weights\crowd_type_model_model.h5')
    return crowd_type_model

def load_duration_model():
    duration_model=tf.keras.models.load_model("weights\duration_model_model.h5")
    return duration_model

crowded_model=load_crowded_model()
crowd_type_model=load_crowd_type_model()
duration_model=load_duration_model()


def predict_crowd(Start_long, Start_late, end_ong, end_late, weather, start_time):
    input_data = pd.DataFrame({
        'start_hour': [start_time.hour],
        'start_minute': [start_time.minute],
        'Start_long': [Start_long],
        'Start_late': [Start_late],
        'end_ong': [end_ong],
        'end_late': [end_late],
        'weather': [weather]
    })
    input_data=preprocessor.transform(input_data)
    is_crowded = np.argmax(crowded_model.predict(input_data)[0],axis=0)
    print(is_crowded)
    crowd_type = crowd_type_model.predict(input_data)[0]
    crowd_type = np.argmax(crowd_type,axis=0)
    duration = duration_model.predict(input_data)[0][0]
    
    is_crowded = 'Yes' if is_crowded == 1 else 'No'
    crowd_type = le_crowd_type.classes_[crowd_type]
    crowd_type=label_encoders['crowd_type'].classes_[crowd_type]
    if is_crowded=='No':
        crowd_type='No Crowds'
    return {
        'is_crowded': is_crowded,
        'crowd_type': crowd_type,
        'expected_duration': str(round(duration,2))+' minutes'
    }


