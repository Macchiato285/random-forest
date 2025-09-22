import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# Load CSV
df = pd.read_csv("data.csv")

# Chọn 4 cột input và 1 cột output
input_columns = ["radius_mean", "texture_mean", "perimeter_mean", "area_mean"]
output_column = "diagnosis"


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    if request.method == "POST":
        query = {col: request.form.get(col) for col in input_columns}

        # Lọc dữ liệu trong CSV
        result = df.copy()
        for col, val in query.items():
            result = result[result[col].astype(str) == val]

        if not result.empty:
            prediction = result.iloc[0][output_column]
        else:
            prediction = "⚠️ Không tìm thấy kết quả phù hợp trong dữ liệu"

    return render_template("index.html",
                           input_columns=input_columns,
                           output_column=output_column,
                           prediction=prediction)


if __name__ == "__main__":
    app.run(debug=True)
