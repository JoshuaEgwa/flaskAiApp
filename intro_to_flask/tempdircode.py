import os
from flask import send_from_directory, Blueprint
from intro_to_flask import app

tempdir_blueprint = Blueprint('temp', __name__)

@tempdir_blueprint.route('/temp/<filename>')
def gettempfile(filename):
    return send_from_directory('temp', filename)