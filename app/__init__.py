# #region agent log
import sys
import json
import flask
# #endregion agent log

# #region agent log
log_data = {
    "sessionId": "debug-session",
    "runId": "run1",
    "hypothesisId": "A",
    "location": "app/__init__.py:1",
    "message": "Flask import path and version check",
    "data": {
        "flask_module_path": flask.__file__,
        "flask_version": flask.__version__,
        "has_app_ctx_stack": hasattr(flask, '_app_ctx_stack'),
        "python_path": sys.path[:5],
        "sys_executable": sys.executable,
        "is_venv": hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix)
    },
    "timestamp": __import__('time').time() * 1000
}
with open('/Users/stevendungan/projects/personal/music-list/.cursor/debug.log', 'a') as f:
    f.write(json.dumps(log_data) + '\n')
# #endregion agent log

from flask import Flask
# #region agent log
log_data = {
    "sessionId": "debug-session",
    "runId": "run1",
    "hypothesisId": "B",
    "location": "app/__init__.py:2",
    "message": "After Flask import, checking _app_ctx_stack availability",
    "data": {
        "flask_has_app_ctx_stack": hasattr(Flask, '_app_ctx_stack'),
        "flask_module_has_app_ctx_stack": hasattr(flask, '_app_ctx_stack'),
        "flask_dir_has_underscore_items": [x for x in dir(flask) if x.startswith('_app')]
    },
    "timestamp": __import__('time').time() * 1000
}
with open('/Users/stevendungan/projects/personal/music-list/.cursor/debug.log', 'a') as f:
    f.write(json.dumps(log_data) + '\n')
# #endregion agent log

# #region agent log
try:
    import flask_sqlalchemy
    log_data = {
        "sessionId": "debug-session",
        "runId": "run1",
        "hypothesisId": "C",
        "location": "app/__init__.py:3",
        "message": "Flask-SQLAlchemy import successful",
        "data": {
            "flask_sqlalchemy_imported": True,
            "flask_sqlalchemy_version": flask_sqlalchemy.__version__
        },
        "timestamp": __import__('time').time() * 1000
    }
except ImportError as e:
    log_data = {
        "sessionId": "debug-session",
        "runId": "run1",
        "hypothesisId": "C",
        "location": "app/__init__.py:3",
        "message": "Flask-SQLAlchemy import failed",
        "data": {
            "flask_sqlalchemy_imported": False,
            "error_type": type(e).__name__,
            "error_message": str(e),
            "error_args": list(e.args) if hasattr(e, 'args') else []
        },
        "timestamp": __import__('time').time() * 1000
    }
with open('/Users/stevendungan/projects/personal/music-list/.cursor/debug.log', 'a') as f:
    f.write(json.dumps(log_data) + '\n')
# #endregion agent log

from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from config import Config


app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)
migrate = Migrate(app, db)
login = LoginManager(app)
login.login_view = 'login'


from app import routes, models, errors
