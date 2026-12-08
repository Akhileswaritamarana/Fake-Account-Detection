
#! C:/Users/harin/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type:text/html\n\n");
from flask import Flask, request, render_template, redirect,url_for,flash
#from werkzeug.serving import run_simple
#from werkzeug.wsgi import DispatcherMiddleware
import joblib
import mysql.connector as my
import webbrowser
import subprocess

def open():
       webbrowser.open('http://127.0.0.1:5000')
def connector():
              # connector to MySQL database (adjust credentials if needed)
              try:
                     conn = my.connect(host="localhost", user="root", password="", database="fakeaccount")
                     cursor = conn.cursor()
                     return conn, cursor
              except Exception as e:
                     # if DB is not available, return None so callers can handle it
                     print("DB connector error:", e)
                     return None, None

app = Flask(__name__)

@app.route('/')
def register():
    return render_template('register.html')

@app.route('/sample1', methods=['GET', 'POST'])
def sample1():
    if request.method == 'POST':
        email = request.form['email']
        name = request.form['name']
        password = request.form['password']    
              # check if email already exists in DB
              conn, cursor = connector()
              se = None
              if conn is not None and cursor is not None:
                     try:
                            s = "select * from user_details where Email = %s"
                            cursor.execute(s, (email,))
                            se = cursor.fetchone()
                     except Exception as e:
                            print('DB select error:', e)
                     finally:
                            try:
                                   cursor.close()
                                   conn.close()
                            except Exception:
                                   pass

              if se is None:
                        # insert new user (if DB available)
                        conn, cursor = connector()
                        if conn is not None and cursor is not None:
                               try:
                                      sql = "INSERT INTO user_details(user_id, password, Email) VALUES (%s, %s, %s)"
                                      val = (name, password, email)
                                      cursor.execute(sql, val)
                                      conn.commit()
                               except Exception as e:
                                      print('DB insert error:', e)
                               finally:
                                      try:
                                             cursor.close()
                                             conn.close()
                                      except Exception:
                                             pass
                        # Redirect to the sample2 page (uses ML model)
                        return redirect('/sample2')
              else:
                        return redirect('/login')
       # Redirect to the register page if it's a GET request

@app.route('/sample2', methods=['GET', 'POST'])
def sample2():
       if request.method == 'POST':
              posts = request.form.get('posts')
              followers = request.form.get('followers')
              following = request.form.get('following')
              bio = request.form.get('bio')
              pic = request.form.get('pic')
              likes = request.form.get('likes')
              caption = request.form.get('caption')
              interval = request.form.get('interval')
              # Convert numeric fields to floats/ints as required by the model
              try:
                     posts = float(posts) if posts else 0.0
                     followers = float(followers) if followers else 0.0
                     following = float(following) if following else 0.0
                     likes = float(likes) if likes else 0.0
                     interval = float(interval) if interval else 0.0
              except ValueError:
                     # If conversion fails, show an error message
                     return render_template('target1.html', error='Please enter numeric values for posts/followers/following/likes/interval')
              if pic=='yes':
                     picc=1
              else:
                     picc=0
              val = [posts,followers,following,bio,picc,likes,caption,interval]
              try:
                     model = joblib.load('ML_file_2')
                     result = model.predict([val])
              except Exception as e:
                     print('Model load/predict error:', e)
                     return render_template('target1.html', error='Model error')
              if result[0]==0:
                     resultss='fake'
                     return render_template("resultss.html",results=resultss)
              else:
                     resultss='real'
                     return render_template("resultss.html",results=resultss)
       return render_template('target1.html')

@app.route('/login',methods=['GET','POST'])
def login():
    if request.method == 'POST':
        name = request.form.get('name')
        password=request.form.get('password')
        conn,cursor = connector()
        if conn is None or cursor is None:
            # DB not available; fallback to sign-in page
            print('DB not available')
            return redirect('/sample1')
        s = "select * from user_details where name like '%{}%' and password like '%{}%' ".format(name,password)
        try:
            cursor.execute(s)
            se=cursor.fetchone()
        except Exception as e:
            print('DB query error:', e)
            return redirect('/sample1')
        if se==None:
            print("sign in")
            return redirect('/sample1')
        else:
            return redirect('/sample2')
    return render_template('login.html')

if __name__ == '__main__':
       open()
       app.run(debug=True)
