from flask import Flask, request, jsonify
from database import connect_to_db, add_user, allow_user, get_all_users, get_one_user
from werkzeug.security import generate_password_hash
from flask_jwt_extended import JWTManager, get_jwt_identity, create_access_token, jwt_required
connect_to_db()

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "super-secter-key"
jwt = JWTManager(app)

@app.route('/register', methods=['POST'])
def registerUser():
    if not request.is_json:
        return jsonify({"error": 'json is required'}), 400
    data = request.json
    email = data.get('email')
    password = generate_password_hash(data.get('password'))
    result =  add_user(email, password)
    if result:
     return jsonify({"message": 'user added'}), 201
    return jsonify({"error": 'User already exists'}), 409
   

@app.route("/login", methods=['POST'])
def login_user():
    if not request.is_json:
        return jsonify({'error': 'email & password are required to login'}), 400
    data = request.json
    email = data.get('email')
    password = data.get('password')
    result = allow_user(email, password)
    if result is None: return jsonify({'error': 'user not found'}), 404
    if result:
        access_token = create_access_token(identity=email)
        return jsonify({"message": 'Login success', "token": access_token}), 200
    return jsonify({"error": 'invalid credentials'}), 401

@app.route("/users/<int:id>")
def get_user(id):
    result = get_one_user(id)
    if result is None:
        return jsonify({'error': 'user not found'}), 404
    return jsonify(result)

@app.route('/users')    
def get_users():
    return get_all_users()

@app.route('/profile')
@jwt_required()
def get_user_identity():
    user = get_jwt_identity()
    return jsonify({'user': user})
    
if __name__ == '__main__':
    app.run(debug=True)