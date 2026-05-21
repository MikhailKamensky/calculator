from flask import Flask, request, jsonify, send_from_directory
import os

app = Flask(__name__, static_folder="static")


@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    expression = data.get("expression", "")

    try:
        # Безопасное вычисление: только цифры и операторы
        allowed = set("0123456789+-*/.() ")
        if not all(c in allowed for c in expression):
            return jsonify({"result": None, "error": "Недопустимые символы"})

        result = eval(expression)

        # Форматирование результата
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        elif isinstance(result, float):
            result = round(result, 10)

        return jsonify({"result": result, "error": None})

    except ZeroDivisionError:
        return jsonify({"result": None, "error": "Деление на ноль"})
    except Exception:
        return jsonify({"result": None, "error": "Ошибка выражения"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
