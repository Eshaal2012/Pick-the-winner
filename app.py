from flask import Flask, render_template,request
import mysql.connector
app=Flask(__name__)
def get_db():
    return mysql.connector.connect(
        host="",
        user="",
        password="",
        database=""
    )
app.route('/')
def index():
    return render_template('index.html')
@app.route("/details",methods=['POST'])
def details():
    user_name=request.form.get['user_name']
    phone_number=request.form.get['contact_number']
    number_of_items=request.form.get['number_of_items']
    total_amount=request.form.get['amount']
    current_date=request.form.get['date']
    db=get_db()
    cursor=db.cursor()
    cursor.execute("""INSERT INTO Customer_details (Customer_name,Phone_number,Number_of_Items,Total_amount,Current_date) VALUES (%s,%s,%s,%s,%s)""",(user_name,phone_number,number_of_items,total_amount,current_date))
    db.commit()
    cursor.close()
    db.close()
    return render_template ("page.html")
@app.route("/winner")
def winner():
    db=get_db()
    cursor=db.cursor()
    cursor.execute("""SELECT Customer_name,Phone_number,Total_amount FROM Customer_details WHERE Date_of_Purchase=CURDATE() Order by Total_amount DESC LIMIT 1""")
    row=cursor.fetchone()
    cursor.close()
    db.close()
    if row:
        return render_template("page.html",user_name=row[0],phone_number=row[1])
    else:
        return render_template("page.html")
if __name__=="__main__":
 app.run(host="0.0.0.0",port=3306,debug=True)
