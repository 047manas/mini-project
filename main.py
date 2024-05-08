from flask import Flask,render_template,request,redirect
from flask_sqlalchemy import SQLAlchemy
import json

local_server=True
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:@localhost/med'
db = SQLAlchemy(app)
class Pillinfo(db.Model):
    Medname = db.Column(db.String(50), primary_key=True)
    meddosage= db.Column(db.String(50), unique=False, nullable=False)
    medcontent = db.Column(db.Integer, unique=False, nullable=False)
    medunits= db.Column(db.Integer, unique=False, nullable=False)
    medexp= db.Column(db.Date, unique=False, nullable=False)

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
        medexp = request.form["MedicineExpDate"]
        entry=Pillinfo(Medname=Medname,meddosage=meddosage,medcontent=medcontent,medunits=medunits,medexp=medexp)
        db.session.add(entry)
        db.session.commit()
        return redirect('/inventory')
    else:
        return render_template('medform.html')
@app.route('/inventory')
def inventory():
    all_data = Pillinfo.query.all()
    return render_template('inventory.html',Meddata=all_data)
@app.route('/update/<string:Medname>', methods=['GET', 'POST'])
def update(Medname):
    med_data = Pillinfo.query.filter_by(Medname=Medname).first()

    if request.method == 'POST':
        med_data.Medname = request.form['MedicineName']
        med_data.meddosage = request.form['MedicineDosage']
        med_data.medcontent = request.form['MedicineContent']
        med_data.medunits = request.form['MedicineUnit']
        med_data.medexp = request.form['MedicineExpDate']

        db.session.commit()
        return redirect('/inventory')
    else:
        return render_template('update.html', med_data=med_data)
@app.route('/delete/<string:Medname>',methods=['GET','POST'])
def delete(Medname):
    del_data = Pillinfo.query.get(Medname)
    db.session.delete(del_data)
    db.session.commit()
    return redirect('/inventory')
@app.route('/logout')
def logout():
    pass
if __name__ == '__main__':
    app.run(debug=True)