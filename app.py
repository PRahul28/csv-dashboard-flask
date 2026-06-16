from flask import Flask, render_template, request
import pandas as pd
import time

import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/upload', methods=['POST'])
def upload():

    file = request.files['csv_file']

    file.save("uploads/data.csv")

    df = pd.read_csv("uploads/data.csv")

    table = df.head().to_html()

    columns = df.columns.tolist()

    return render_template(
        "result.html",
        table=table,
        columns=columns
    )

@app.route('/chart', methods=['POST'])
def chart():

    x_col = request.form['x_col']
    y_col = request.form['y_col']
    chart_type = request.form['chart_type']

    df = pd.read_csv("uploads/data.csv")

    plt.figure(figsize=(8, 5))

    if chart_type == "bar":
        plt.bar(df[x_col], df[y_col])

    elif chart_type == "line":
        plt.plot(df[x_col], df[y_col])

    elif chart_type == "pie":
        plt.pie(df[y_col], labels=df[x_col], autopct='%1.1f%%')

    plt.title("CSV Visualization")

    import time
    filename = f"chart_{int(time.time())}.png"
    path = f"static/charts/{filename}"

    plt.savefig(path)
    plt.close()

    return render_template(
        "chart.html",
        chart_url=f"/static/charts/{filename}"
    )
    
if __name__ == "__main__":
    app.run(debug=True)