from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# The algorithm that converts numbers to Roman Numerals
def convert_to_roman(num):
    val = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    syb = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
    roman_num = ''
    i = 0
    while num > 0:
        for _ in range(num // val[i]):
            roman_num += syb[i]
            num -= val[i]
        i += 1
    return roman_num

# The HTML User Interface (Frontend)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Roman Numeral Converter</title>
    <style>
        body { font-family: Arial, sans-serif; text-align: center; margin-top: 100px; background-color: #f4f6f9; }
        .box { background: white; padding: 30px; display: inline-block; border-radius: 8px; box-shadow: 0px 4px 10px rgba(0,0,0,0.1); }
        input { padding: 10px; font-size: 16px; border: 1px solid #ccc; border-radius: 4px; }
        button { padding: 10px 20px; font-size: 16px; background-color: #007bff; color: white; border: none; border-radius: 4px; cursor: pointer; }
        h2 { color: #333; }
    </style>
</head>
<body>
    <div class="box">
        <h1>Roman Numeral Converter</h1>
        <form method="POST" action="/convert">
            <input type="number" name="number" placeholder="Enter a number (e.g. 2026)" min="1" max="3999" required>
            <button type="submit">Convert</button>
        </form>
        {% if result %}
            <h2>Result: <span style="color: #007bff;">{{ result }}</span></h2>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route('/', methods=['GET'])
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/convert', methods=['POST'])
def convert():
    try:
        number = int(request.form['number'])
        roman = convert_to_roman(number)
        return render_template_string(HTML_TEMPLATE, result=roman)
    except Exception as e:
        return render_template_string(HTML_TEMPLATE, result="Invalid Input")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
