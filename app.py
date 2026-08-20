from flask import Flask, render_template, request, session
import os
from yourappdb import query_db, get_db
from flask import g

app = Flask(__name__)
app.secret_key="any string"
def init_db():
    with app.app_context():
        db = get_db()
        with app.open_resource('schema.sql', mode='r') as f:
            db.cursor().executescript(f.read())
        db.commit()
init_db()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route("/")
def hello_world():
    user = query_db('select * from contacts')
    the_username = "anonyme"
    one_user = query_db('select * from contacts where first_name = ?',
                [the_username], one=True)
    return render_template("hey.html", users=user, one_user=one_user, the_title="my title")
@app.route("/add_one_user", methods=["GET","POST"])
def add_one_user():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslescountry= query_db("select * from country")

        one_user = query_db("insert into user (username,email,password,phone,country_id) values (:username,:email,:password,:phone,:country_id)",hey)
        user = query_db('select * from user')

        last_user = query_db("select * from user where email = ? and password = ?",[hey["email"], hey["password"]], one=True)
        session["current_user_id"]=last_user["id"]
        for x in ['username','email','password','phone','country_id']:
            session[x]=hey[x]


        return render_template("userform.html", users=user, one_user=one_user, the_title="add new user", touslescountry=touslescountry)


    touslescountry= query_db("select * from country")

    user = query_db('select * from user')
    one_user = query_db("select * from user limit 1", one=True)
    return render_template("userform.html", users=user, one_user=one_user, the_title="add new user", touslescountry=touslescountry)


@app.route("/user_sign_out", methods=["GET","POST"])
def user_sign_out():
    if request.method == 'POST':
        session["current_user_id"]=""
        for x in ['username','email','password','phone','country_id']:
            session[x]=""
        return redirect("/")


@app.route("/user_log_in", methods=["GET","POST"])
def user_login():
    if request.method == 'POST':
        hey=request.form
        last_user = query_db("select * from user where email = ? and password = ?",[hey["email"], hey["password"]], one=True)
        try:
            session["current_user_id"]=last_user["id"]
            for x in ['username','email','password','phone','country_id']:
                session[x]=hey[x]
        except:
            return render_template("userlogin.html")
    return render_template("userlogin.html")
@app.route("/add_one_country", methods=["GET","POST"])
def add_one_country():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into country (name) values (:name)",hey)
        user = query_db('select * from country')

        return render_template("countryform.html", countrys=user, one_user=one_user, the_title="add new country")


    user = query_db('select * from country')
    one_user = query_db("select * from country limit 1", one=True)
    return render_template("countryform.html", countrys=user, one_user=one_user, the_title="add new country")

@app.route("/add_one_dependency", methods=["GET","POST"])
def add_one_dependency():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into dependency (name,description) values (:name,:description)",hey)
        user = query_db('select * from dependency')

        return render_template("dependencyform.html", dependencys=user, one_user=one_user, the_title="add new dependency")


    user = query_db('select * from dependency')
    one_user = query_db("select * from dependency limit 1", one=True)
    return render_template("dependencyform.html", dependencys=user, one_user=one_user, the_title="add new dependency")

@app.route("/add_one_dependency_data", methods=["GET","POST"])
def add_one_dependency_data():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesdependency= query_db("select * from dependency")

        one_user = query_db("insert into dependency_data (dependency_id,attribute,value) values (:dependency_id,:attribute,:value)",hey)
        user = query_db('select * from dependency_data')

        return render_template("dependency_dataform.html", dependency_datas=user, one_user=one_user, the_title="add new dependency_data", touslesdependency=touslesdependency)


    touslesdependency= query_db("select * from dependency")

    user = query_db('select * from dependency_data')
    one_user = query_db("select * from dependency_data limit 1", one=True)
    return render_template("dependency_dataform.html", dependency_datas=user, one_user=one_user, the_title="add new dependency_data", touslesdependency=touslesdependency)

@app.route("/add_one_package", methods=["GET","POST"])
def add_one_package():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into package (name,description) values (:name,:description)",hey)
        user = query_db('select * from package')

        return render_template("packageform.html", packages=user, one_user=one_user, the_title="add new package")


    user = query_db('select * from package')
    one_user = query_db("select * from package limit 1", one=True)
    return render_template("packageform.html", packages=user, one_user=one_user, the_title="add new package")

@app.route("/add_one_package_data", methods=["GET","POST"])
def add_one_package_data():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesdependency= query_db("select * from dependency")

        one_user = query_db("insert into package_data (dependency_id,attribute,value) values (:dependency_id,:attribute,:value)",hey)
        user = query_db('select * from package_data')

        return render_template("package_dataform.html", package_datas=user, one_user=one_user, the_title="add new package_data", touslesdependency=touslesdependency)


    touslesdependency= query_db("select * from dependency")

    user = query_db('select * from package_data')
    one_user = query_db("select * from package_data limit 1", one=True)
    return render_template("package_dataform.html", package_datas=user, one_user=one_user, the_title="add new package_data", touslesdependency=touslesdependency)

@app.route("/add_one_commandline_load_dependency", methods=["GET","POST"])
def add_one_commandline_load_dependency():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesuser= query_db("select * from user")

        touslesdependency= query_db("select * from dependency")

        touslesterminal_console= query_db("select * from terminal_console")

        one_user = query_db("insert into commandline_load_dependency (user_id,dependency_id,datetime,terminal_console_id,datetime,datetime_end,complete) values (:user_id,:dependency_id,:datetime,:terminal_console_id,:datetime,:datetime_end,:complete)",hey)
        user = query_db('select * from commandline_load_dependency')

        return render_template("commandline_load_dependencyform.html", commandline_load_dependencys=user, one_user=one_user, the_title="add new commandline_load_dependency", touslesuser=touslesuser, touslesdependency=touslesdependency, touslesterminal_console=touslesterminal_console)


    touslesuser= query_db("select * from user")

    touslesdependency= query_db("select * from dependency")

    touslesterminal_console= query_db("select * from terminal_console")

    user = query_db('select * from commandline_load_dependency')
    one_user = query_db("select * from commandline_load_dependency limit 1", one=True)
    return render_template("commandline_load_dependencyform.html", commandline_load_dependencys=user, one_user=one_user, the_title="add new commandline_load_dependency", touslesuser=touslesuser, touslesdependency=touslesdependency, touslesterminal_console=touslesterminal_console)

@app.route("/add_one_commandline_load_package", methods=["GET","POST"])
def add_one_commandline_load_package():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesuser= query_db("select * from user")

        touslespackage= query_db("select * from package")

        touslesterminal_console= query_db("select * from terminal_console")

        one_user = query_db("insert into commandline_load_package (user_id,package_id,datetime,complete,terminal_console_id,datetime_end) values (:user_id,:package_id,:datetime,:complete,:terminal_console_id,:datetime_end)",hey)
        user = query_db('select * from commandline_load_package')

        return render_template("commandline_load_packageform.html", commandline_load_packages=user, one_user=one_user, the_title="add new commandline_load_package", touslesuser=touslesuser, touslespackage=touslespackage, touslesterminal_console=touslesterminal_console)


    touslesuser= query_db("select * from user")

    touslespackage= query_db("select * from package")

    touslesterminal_console= query_db("select * from terminal_console")

    user = query_db('select * from commandline_load_package')
    one_user = query_db("select * from commandline_load_package limit 1", one=True)
    return render_template("commandline_load_packageform.html", commandline_load_packages=user, one_user=one_user, the_title="add new commandline_load_package", touslesuser=touslesuser, touslespackage=touslespackage, touslesterminal_console=touslesterminal_console)

@app.route("/add_one_terminal_console", methods=["GET","POST"])
def add_one_terminal_console():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into terminal_console (lat,lon,name) values (:lat,:lon,:name)",hey)
        user = query_db('select * from terminal_console')

        return render_template("terminal_consoleform.html", terminal_consoles=user, one_user=one_user, the_title="add new terminal_console")


    user = query_db('select * from terminal_console')
    one_user = query_db("select * from terminal_console limit 1", one=True)
    return render_template("terminal_consoleform.html", terminal_consoles=user, one_user=one_user, the_title="add new terminal_console")

@app.route("/add_one_terminal_console_status", methods=["GET","POST"])
def add_one_terminal_console_status():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesterminal_console= query_db("select * from terminal_console")

        touslesuser= query_db("select * from user")

        one_user = query_db("insert into terminal_console_status (status,terminal_console_id,user_id) values (:status,:terminal_console_id,:user_id)",hey)
        user = query_db('select * from terminal_console_status')

        return render_template("terminal_console_statusform.html", terminal_console_statuss=user, one_user=one_user, the_title="add new terminal_console_status", touslesterminal_console=touslesterminal_console, touslesuser=touslesuser)


    touslesterminal_console= query_db("select * from terminal_console")

    touslesuser= query_db("select * from user")

    user = query_db('select * from terminal_console_status')
    one_user = query_db("select * from terminal_console_status limit 1", one=True)
    return render_template("terminal_console_statusform.html", terminal_console_statuss=user, one_user=one_user, the_title="add new terminal_console_status", touslesterminal_console=touslesterminal_console, touslesuser=touslesuser)

