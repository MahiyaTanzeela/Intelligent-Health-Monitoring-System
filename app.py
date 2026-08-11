import os
import MySQLdb
from flask import Flask, session, url_for, redirect, render_template, request, abort, flash
from database import db_connect
from database import db_connect,vit_act,view_vit,user_reg,user_loginact,user_viewimages,vit_info,get_recomendations,get_disease_recommendations
from database import db_connect 
from werkzeug.utils import secure_filename
print("RUNNING THIS APP:", __file__)

app = Flask(__name__)
app.secret_key = os.urandom(24)
PEOPLE_FOLDER = os.path.join('static', 'images')
app.config['UPLOAD_FOLDER'] = PEOPLE_FOLDER

@app.route("/")
def FUN_root():
    return render_template("index.html")

@app.route("/index.html")
def logout():
    return render_template("index.html")

# @app.route("/upload.html")
# def upload():
#     return render_template("upload.html")

@app.route("/register.html")
def reg():
    return render_template("register.html")

@app.route("/login.html")
def login():
    return render_template("login.html")

# @app.route("/upload.html")
# def up():
#     username = session['username']
#     data = view_vit(username)
#     return render_template("upload.html" , data = data)

@app.route("/viewdata.html")
def up1():
    return render_template("viewdata.html")

# -------------------------------------------register-------------------------------------------------------
@app.route("/regact", methods = ['GET','POST'])
def registeract():
   if request.method == 'POST':    
      id="0"
      status = user_reg(id,request.form['username'],request.form['password'],request.form['email'],request.form['mobile'],request.form['address'])
      if status == 1:
       return render_template("login.html",m1="sucess")
      else:
       return render_template("register.html",m1="failed")


@app.route("/Vitaminact", methods=['GET', 'POST'])
def Vitaminact1():
    if request.method == 'POST':
        username = session['username']
        status = vit_act(username, request.form['vita'], request.form['vitb'], request.form['vitc'],
                         request.form['vitd'], request.form['vite'], request.form['vitek'])

        print("Status Data: ", status)

        # Checking deficiency status for each vitamin
        vara = "Deficient" if status[0] == 1 else "In Range"
        varb = "Deficient" if status[1] == 1 else "In Range"
        varc = "Deficient" if status[2] == 1 else "In Range"
        vard = "Deficient" if status[3] == 1 else "In Range"
        vare = "Deficient" if status[4] == 1 else "In Range"
        vark = "Deficient" if status[5] == 1 else "In Range"

        # Get general and disease recommendations
        reco = get_recomendations(status[6])
        
        # Get disease and medicine recommendations
        recom = get_disease_recommendations(status[7])
        
        disease_name = recom.get("disease", "No disease found")
        medicine_name = recom.get("medicine", "No medicine recommendation found")

        # Print disease and medicine details
        print("Predicted Disease:", disease_name)
        print("Recommended Medicine:", medicine_name)

        # Image selection based on recommendation
        images = {
            1: 'fd.jpg',
            2: 'fcvmd.jpg',
            3: 'cereals.jpg',
            4: 'dryfruits.jpg',
            5: 'fruits.jpg',
            6: 'vegetables.jpg'
        }
        full_filename = os.path.join(app.config['UPLOAD_FOLDER'], images.get(status[6], 'default.jpg'))

        if status:
            return render_template("upload.html", m1="success",
                                   first=vara, second=varb, third=varc, fourth=vard,
                                   fifth=vare, sixth=vark, seventh=reco[0],
                                   eight=disease_name, ninth=medicine_name,
                                   user_image=full_filename)
        else:
            return render_template("userhome.html", m1="failed")

#--------------------------------------------Login-----------------------------------------------------
@app.route("/loginact", methods=['GET', 'POST'])
def useract():
    if request.method == 'POST':
        status = user_loginact(request.form['username'], request.form['password'])
        print(status)
        if status == 1:
            session['username'] = request.form['username']                             
            return render_template("userhome.html", m1="sucess")
        else:
            return render_template("login.html", m1="Login Failed")
#-------------------------------------------Upload Image----------------------------------
# @app.route("/upload", methods = ['GET','POST'])
# def upload():
#    if request.method == 'POST':    
#       id="0"
#       status = user_upload(id,request.form['name'],request.form['image'])
#       if status == 1:
#        return render_template("upload.html",m1="sucess")
#       else:
#        return render_template("upload.html",m2="failed")
#--------------------------------------View Images-----------------------------------------
@app.route("/viewimage.html")
def viewimages():
    data = user_viewimages(session['username'])
	 
    print(data)
    return render_template("viewimage.html",user = data)



@app.route("/track")
def track():
    username = request.args.get('username')
    vita = request.args.get('vita')
    vitb = request.args.get('vitb')
    vitc = request.args.get('vitc')
    vitd = request.args.get('vit')
    vite = request.args.get('vite')

    data = vit_info(username,vita,vitb,vitc,vitd,vite)
    print("dddddddddddddddddddddddddddd")
    print(data)
    print("dddddddddddddddddddddddddddd")
    print(data)
    return render_template("viewimage.html",m1="sucess",data=data)

       
# ----------------------------------------------Update Item------------------------------------------
if __name__ == "__main__":
    app.run(debug=True, host='127.0.0.1', port=5000,use_reloader=False)
