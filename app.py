from flask import Flask, render_template, request
import pickle
import pandas as pd

# Initialize Flask App
app = Flask(__name__)

# Load Trained Model
model = pickle.load(open("model/house_price_model.pkl", "rb"))

# Home Route
@app.route("/")
def home():
    return render_template("index.html")


# Prediction Route
@app.route("/predict", methods=["POST"])
def predict():

    overall_qual = float(request.form["overall_qual"])
    gr_liv_area = float(request.form["gr_liv_area"])
    garage_cars = float(request.form["garage_cars"])
    total_bsmt_sf = float(request.form["total_bsmt_sf"])

    input_df = pd.DataFrame([{
        "OverallQual": overall_qual,
        "GrLivArea": gr_liv_area,
        "GarageCars": garage_cars,
        "TotalBsmtSF": total_bsmt_sf
    }])

    prediction = model.predict(input_df)[0]
    formatted_price = "{:,.2f}".format(prediction)

    # Decide image based on price
    if prediction < 150000:
        image = "low.jpg"
    elif prediction < 300000:
        image = "medium.jpg"
    else:
        image = "high.jpg"

    return render_template(
        "result.html",
        overall_qual=overall_qual,
        gr_liv_area=gr_liv_area,
        garage_cars=garage_cars,
        total_bsmt_sf=total_bsmt_sf,
        prediction=formatted_price,
        image=image
    )




# Run App
if __name__ == "__main__":
    app.run(debug=True)

