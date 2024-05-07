from flask import Flask,render_template,request,redirect
from flask_sqlalchemy import SQLAlchemy
import json

local_server=True
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:@localhost/pillinfo'
db = SQLAlchemy(app)
class Med(db.Model):
    Medname = db.Column(db.String(50), primary_key=True)
    meddosage= db.Column(db.Float, unique=False, nullable=False)
    medcontent = db.Column(db.Integer, unique=False, nullable=False)
    medunits= db.Column(db.Integer, unique=False, nullable=False)
    meddate= db.Column(db.Date, unique=False, nullable=False)

@app.route('/',methods=['GET','POST'])
def login():
    if request.method == 'POST':
        datau = request.form['username']
        datap = request.form['password']
        if datau == 'admin' and datap == '123456':
            return redirect('/inventory')
        else:
            return 'wrong username or password'
    else:
        return render_template('login.html')
@app.route('/medform',methods=['GET','POST'])
def medform():
    if request.method == 'POST':
        Medname = request.form["MedicineName"]
        meddosage = request.form["MedicineDosage"]
        medcontent = request.form["MedicineContent"]
        medunits = request.form["MedicineUnit"]
        meddate = request.form["MedicineExpDate"]
        entry=Med(Medname=Medname,meddosage=meddosage,medcontent=medcontent,medunits=medunits,meddate=meddate)
        db.session.add(entry)
        db.session.commit()
        return redirect('/inventory')
    else:
        return render_template('medform.html')
@app.route('/inventory')
def inventory():
    all_data = Med.query.all()
    return render_template('inventory.html',Meddata=all_data)
@app.route('/logout')
def logout():
    pass
if __name__ == '__main__':
    app.run(debug=True)