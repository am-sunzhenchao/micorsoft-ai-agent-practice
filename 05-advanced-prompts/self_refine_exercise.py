from flask import Flask, jsonify, request

app = Flask(__name__)
MAX_NAME_LENGTH = 100


@app.get("/")
def hello():
    name = (request.args.get("name") or "").strip()[:MAX_NAME_LENGTH]
    if not name:
        name = "World"
    # 返回 JSON 而非拼接 HTML，避免 name 中的 <script> 等造成 XSS
    return jsonify(message=f"Hello, {name}!")


if __name__ == "__main__":
    app.run()
