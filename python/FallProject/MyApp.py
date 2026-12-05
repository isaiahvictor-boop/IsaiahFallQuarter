# import the Flask library into this file
from flask import Flask, render_template

# Create a new Flask app named  "app"
app = Flask(__name__)

# APP DATA
reportCard = [
    {
        "name": "ethical",
        "grade": "B+",
        "research": "Microsoft is good with ethicality"
    },
    {
        "name": "Legal",
        "grade": "B+",
        "research": "Microsoft is good with law"
    },
    {
        "name": "Philanthropy",
        "grade": "B+",
        "research": "Microsoft is good with philanthropy"
    },
    {
        "name": "economic",
        "grade": "B+",
        "research": "Microsoft is good with economics"
    },
]

# Create a home page for our flask app (website)
@app.route('/') # the route for the home page
def Index():
    return render_template("index.html") # Load the index html template

if __name__ == '__main__':
    app.run(debug = True)

@app.route('/ethical') # the route for the home page
def ethical():
     loop through ebery dictionary in the reportcard list
     for pillar in reportcar:
         # checkif this is the "ethical" dictionary
         if pillar["name"] == "ethical":
             # send only the ethical dictionary to ethical.html
    return render_template("ethical.html", pillar = pillar) # Load the index html template

@app.route('/legal') # the route for the home page
def legal():
    return render_template("legal.html") # Load the index html template

@app.route('/philanthropy') # the route for the home page
def philanthropy():
    return render_template("philanthropy.html") # Load the index html template

@app.route('/economic') # the route for the home page
def economic():
    return render_template("economic.html") # Load the index html template