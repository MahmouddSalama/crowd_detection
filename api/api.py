from flask import Flask, request, jsonify
import methods as md 
import pandas as pd
app = Flask(__name__)

@app.route('/detect', methods=['POST'])
def detect():
   
    if request.method == 'POST':
        data = request.form
        Start_long=data['Start_long']
        Start_late=data['Start_late']
        end_ong=data['end_ong']
        end_late=data['end_late']
        start_time=data['start_time']
        weather=data['weather']
        
        start_time = pd.to_datetime(start_time, format='%I:%M %p')  
        
        result = md.predict_crowd(
            Start_long=Start_long,  
            Start_late=Start_late,   
            end_ong=end_ong,
            end_late=end_late,
            start_time=start_time,
            weather=weather,
        )
        print(result)
        return jsonify({'result':result})
    

if __name__ == '__main__':
    app.run(debug=True,host='0.0.0.0',port=5000)