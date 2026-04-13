import jwt

from datetime import datetime, timedelta

from flask import Blueprint, request, jsonify

from models import db, User

 

api = Blueprint('api', __name__)

 

# REGISTER

@api.route('/api/auth/register', methods=['POST'])

def register():

    data = request.get_json()

 

    username = data.get('username')

    email = data.get('email')

    password = data.get('password')

 

    if User.query.filter_by(email=email).first():

        return jsonify({"error": "Email already exists"}), 400

 

    new_user = User(

        username=username,

        email=email,

        password=password

    )

 

    db.session.add(new_user)

    db.session.commit()

 

    token = jwt.encode({

        'user_id': new_user.id,

        'exp': datetime.utcnow() + timedelta(hours=24)

    }, 'secret123', algorithm="HS256")

 

    return jsonify({

        "user": {

            "id": new_user.id,

            "username": new_user.username,

            "email": new_user.email

        },

        "token": token

    })

 

 

# LOGIN

@api.route('/api/auth/login', methods=['POST'])

def login():

    data = request.get_json()

 

    user = User.query.filter_by(email=data.get('email')).first()

 

    if not user or user.password != data.get('password'):

        return jsonify({"error": "Invalid credentials"}), 401

 

    token = jwt.encode({

        'user_id': user.id,

        'exp': datetime.utcnow() + timedelta(hours=24)

    }, 'secret123', algorithm="HS256")

 

    return jsonify({

        "user": {

            "id": user.id,

            "username": user.username,

            "email": user.email

        },

        "token": token

    })

 

 

# GET CURRENT USER

@api.route('/api/users/me', methods=['GET'])

def get_me():

    token = request.headers.get('Authorization')

 

    if not token:

        return jsonify({"error": "Token missing"}), 401

 

    try:

        data = jwt.decode(token, 'secret123', algorithms=["HS256"])

        user = User.query.get(data['user_id'])

 

        return jsonify({

            "id": user.id,

            "username": user.username,

            "email": user.email

        })

    except:

        return jsonify({"error": "Invalid token"}), 401