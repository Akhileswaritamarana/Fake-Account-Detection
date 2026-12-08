#! C:/Users/harin/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type:text/html\n\n");
from flask import Flask,request,render_template,redirect
import mysql.connector as my
import webbrowser
import subprocess
def open():
       webbrowser.open('http://127.0.0.1:5002')
def connector():
       conn=my.connect(host="localhost",user="root",password="",database="fakeaccount")
       cursor=conn.cursor()
       return conn,cursor
app=Flask(__name__)

@app.route('/')
def sigout():
    return render_template('signout.html')

@app.route('/signout',methods=['GET','POST'])
def signout():
       if request.method == 'POST':
              email = request.form['email']
              conn,cursor = connector()
              s = "select * from user_details where Email like '%{}%'".format(email)
              cursor.execute(s)
              se = cursor.fetchone()
              conn.close()
              if se is None:
                     print("please sing in")
                     return redirect('/sample1')
              else:
                     conn,cursor = connector()
                     sql = "DELETE FROM user_details WHERE Email = %s"
                     cursor.execute(sql, (email,))
                     conn.commit()
                     cursor.close()
                     conn.close()
                     return redirect('/sample1')

@app.route('/sample1', methods=['GET', 'POST'])
def sample1():
    if request.method == 'POST':
        email = request.form['email']
        name = request.form['name']
        password = request.form['password']    
        conn, cursor = connector()
        s = "select * from user_details where Email like '%{}%'".format(email)
        cursor.execute(s)
        se=cursor.fetchone()
        conn.close()
        if se==None:
               conn,cursor = connector()
               sql = "INSERT INTO user_details(user_id, password, Email) VALUES (%s, %s, %s)"
               val = (name, password, email)
               cursor.execute(sql,val)
               conn.commit()
               cursor.close()
               conn.close()
               # Run details.py script
               # Redirect to another page after details.py finishes running
               return redirect('/sample2')
        else:
               redirect('/login')
    return render_template('register.html')

@app.route('/sample2', methods=['GET', 'POST'])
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

@app.route('/login',methods=['GET','POST'])
def login():
    if request.method == 'POST':
        name = request.form['name']
        password = request.form['password']
        conn,cursor = connector()
        s = "select * from user_details where user_id like '%{}%' and password like '%{}%' ".format(name,password)
        cursor.execute(s)
        se = cursor.fetchone()
        if se  is None:
            print("sign in")
            return redirect('/sample1')
        else:
            return redirect('/sample2')
    return render_template('login.html')

if __name__=='__main__':
       open()
       app.run(port=5002)
