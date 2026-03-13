from flask import Flask , render_template
app = Flask(__name__)
@app.route('/')
def home():
    return render_template('index.html')
@app.route('/contact')
def liet_data():
    return render_template('contact.html')
@app.route('/about')
def about():
    return render_template('about.html')
@app.route('/project')
def project():
    return render_template('project.html')
@app.route('/predict', methods=['POST', 'GET'])
def predict():
    if request.method == 'POST':
        brand_name = request.form['brand_name']
        owner=request.form['owner']
        age=request.form['age']
        power=request.form['power']
        kms_driven=request.form['kms_driven']
        # print("whatever data i have uploaded")
        # print("labels:-",brand_name,owner,age,power,kms_driven)
        return  render_template('predict.html')
    brand_dict={
        'tvs':0,
        'bajaj':1,'royal enfield':2,'hero':3,'honda':4,
        'suzuki':5,'yamaha':6
        'bmw':7,'ktm':8,'other':9
    }
brand_name=brand_dict[brand_name]
print("labels:-",brand_name,owner,age,power,kms_driven)
labels=[[brand_name,owner,age,power,kms_driven]]
pred=model.predict(labels)
print(type(pred))
pred=np.ravel(pred)
print('output:-',pred)


if __name__ == "__main__":
    app.run(debug=True)