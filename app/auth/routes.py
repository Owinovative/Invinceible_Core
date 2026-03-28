import os
import bcrypt
from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from ..extensions import db
from ..models import User, AuditLog
from datetime import datetime

auth_bp = Blueprint("auth", __name__)

def hash_password(password: str):
    """
    Hash password with bcrypt.
    Store both hash and salt separately because your SQL schema includes both.
    """
    salt = bcrypt.gensalt()
    password_hash = bcrypt.hashpw(password.encode("utf-8"), salt)
    return password_hash, salt

def verify_password(password: str, stored_hash: bytes) -> bool:
    return bcrypt.checkpw(password.encode("utf-8"), stored_hash)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"message": "Username and password are required"}), 400

    user = User.query.filter_by(Username=username, IsActive=True).first()

    if not user:
        return jsonify({"message": "Invalid credentials"}), 401

    if user.IsLocked:
        return jsonify({"message": "Account is locked"}), 403

    if not verify_password(password, user.PasswordHash):
        user.FailedLoginCount += 1

        if user.FailedLoginCount >= 5:
            user.IsLocked = True
            user.LockedUntilAt = datetime.utcnow()

        db.session.commit()

        return jsonify({"message": "Invalid credentials"}), 401

    user.FailedLoginCount = 0
    user.LastLoginAt = datetime.utcnow()
    db.session.commit()

    access_token = create_access_token(identity=str(user.UserID))

    # Optional audit log
    audit = AuditLog(
        UserID=user.UserID,
        ActionType="LOGIN",
        EntityName="Users",
        EntityKey=str(user.UserID),
        OldValue=None,
        NewValue=None
    )
    db.session.add(audit)
    db.session.commit()

    return jsonify({
        "message": "Login successful",
        "access_token": access_token,
        "user_id": user.UserID,
        "username": user.Username
    }), 200


@auth_bp.route("/register", methods=["POST"])
def register():
    """
    Basic admin-side account creation.
    In production, this should be restricted to authorized admin users only.
    """
    data = request.get_json()

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not username or not password:
        return jsonify({"message": "Username and password are required"}), 400

    existing_user = User.query.filter_by(Username=username).first()
    if existing_user:
        return jsonify({"message": "Username already exists"}), 409

    password_hash, salt = hash_password(password)

    new_user = User(
        Username=username,
        Email=email,
        PasswordHash=password_hash,
        PasswordSalt=salt
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({
        "message": "User created successfully",
        "user_id": new_user.UserID
    }), 201