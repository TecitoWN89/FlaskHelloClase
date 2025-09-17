from flask import Flask

app = Flask(__name__)

@app.route('/hello/get', methods=['GET'])
def hello():
    return "Hello, World!"

@app.route('/hello', methods=['POST'])
def post_hello():
    return "Created item"

@app.route('/hello/<string:id>', methods=['PUT'])
def put_hello(id):
    return "Updated item"

@app.route('/hello/<string:id>', methods=['DELETE'])
def delete_hello(id):
    return f"Deleted item with id: {id}"

if __name__ == '__main__':
    app.run(debug=True, port=5000)
    
    