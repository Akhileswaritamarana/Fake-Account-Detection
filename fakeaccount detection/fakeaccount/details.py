
#! C:/Users/harin/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type:text/html\n\n");
from flask import Flask, request, render_template,url_for
import mysql.connector as my
import joblib
import pandas as pd
import webbrowser
def open():
       webbrowser.open('http://127.0.0.1:5000')
def connector():
    try:
        conn = my.connect(host="localhost",user="root",password="",database="fakeaccount")
        cursor = conn.cursor()
        return conn,cursor
    except my.Error as e:
        print("Error connecting to MySQL:", e)
        return None, None

app1 = Flask(__name__)

@app1.route('/')
def registers():
    return render_template('target1.html')

@app1.route('/sample2', methods=['GET', 'POST'])
def sample2():
       if request.method == 'POST':
              posts = request.form['posts']
              followers = request.form['followers']
              following = request.form['following']
              bio = request.form['bio']
              pic = request.form['pic']
              likes = request.form['likes']
              caption = request.form['caption']
              interval = request.form['interval']
              if pic=='yes':
                     picc=1
              else:
                     picc=0
              val = [posts,followers,following,bio,picc,likes,caption,interval]
              model = joblib.load('ML_file_2')
              result = model.predict([val])
              if result[0]==0:
                     resultss='fake'
                     return render_template("/resultss.html",results=resultss)
              else:
                     resultss='real'
                     return render_template("/resultss.html",results=resultss)
       else:
              return render_template('target1.html')

if __name__ == '__main__':
       # Run details app on a different port to avoid collision with other apps
       app1.run(port=5005, debug=True)
