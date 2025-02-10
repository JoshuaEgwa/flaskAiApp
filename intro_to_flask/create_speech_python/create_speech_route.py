import os
import openai
from openai import OpenAI
import re 
from intro_to_flask import app
from pathlib import Path
from markupsafe import escape
import sys 
import json
sys.dont_write_bytecode = True
from flask import render_template, request, Flask, Blueprint, url_for, send_from_directory
import requests
from dotenv import load_dotenv
from .create_speech_form import createSpeechform

load_dotenv()
config_path = os.getenv("CONFIG_PATH", "config.json")

speech_blueprint = Blueprint('createspeech', __name__)
temp_blueprint = Blueprint('temp', __name__)

@temp_blueprint.route('/temp/<filename>')
@app.route('/temp')
def gettempfile(filename):
  # Assuming 'temp' is a directory at the same level as the 'static' directory
  # Adjust the path as necessary
  return send_from_directory('temp',filename)

# Set up OpenAI API key (use environment variable for security)
#openai.api_key = os.getenv("OPENAI_API_KEY")

@speech_blueprint.route('/createspeech', methods=['GET', 'POST'])
@app.route('/createspeech', methods=['GET', 'POST'])

def createspeech():
    form = createSpeechform(request.form)

    if request.method == 'POST':
        if form.validate() == False:
            return render_template('create_speech.html', form=form)
        else:
            
            client = OpenAI()
            
            
            with open(config_path, "r") as f:
                config = json.load(f)
            speech_path = config.get("speech_path", "/default/path")
            speech_file_path = Path(speech_path) / "speech.mp3"
            response = client.audio.speech.create(
                model="tts-1",
                voice="alloy", 
                input=form.prompt.data,
            )


            response.stream_to_file(speech_file_path)
            speech_url = url_for('temp.gettempfile', filename= 'speech.mp3')
            return render_template('create_speech.html',  createspeechprompt= form.prompt.data, createspeechresponse = speech_url, success = True)

    # Save the audio to a file (or send back audio URL if it's hosted)
   #audio_content = response['audio']  # Modify based on actual response format
   #audio_path = "output_audio.mp3"
   #with open(audio_path, "wb") as audio_file:
      # audio_file.write(audio_content)

    elif request.method == 'GET':
        return render_template('create_speech.html', form=form) 

