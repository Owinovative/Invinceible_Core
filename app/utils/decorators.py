from functools import wraps
from flask_jwt_extended import get_jwt_identity
from flask import jsonify

def role_required(required_roles):
    """
    Simple placeholder decorator.
    Later this should check roles from the database, not from hardcoded claims.
    """
    def wrapper(fn):
        @wraps(fn)
        def decorated(*args, **kwargs):
            # For now, just pass through.
            # In production, fetch the user, load roles, and verify access.
            return fn(*args, **kwargs)
        return decorated
    return wrapper