import os
import openai
from openai import OpenAI
from intro_to_flask import app
import sys 
import uuid
sys.dont_write_bytecode = True
from flask import render_template, request, Flask, Blueprint, url_for
import requests
from .create_speech_form import createSpeechform

speech_blueprint = Blueprint('createspeech', __name__)


# Set up OpenAI API key (use environment variable for security)
openai.api_key = os.getenv("OPENAI_API_KEY")

@speech_blueprint.route('/createspeech', methods=['GET', 'POST'])
@app.route('/createspeech', methods=['GET', 'POST'])

def createspeech():
    form = createSpeechform(request.form)

    if request.method == 'POST':
        if not form.validate():
            return render_template('create_speech.html', form=form)
        else:
            
            client = OpenAI()
            random_id = str(uuid.uuid4())[:8]
            speech_file_name = f"tts_{random_id}.mp3"
            
            temp_dir = os.path.join(app.root_path, 'temp')
            os.makedirs(temp_dir, exist_ok=True)
            speech_file_path = os.path.join(temp_dir, speech_file_name)

    # Call OpenAI's TTS API (use OpenAI's API for speech generation)
            response = openai.Audio.create(
            model="tts-1",
            voice="alloy", 
            input=form.prompt.data
    )


            response.stream_to_file(speech_file_path)
            speech_url = url_for('temp.gettempfile', filename= speech_file_name)
            return render_template(
                'create_speech.html',
                form=form,
                success= True,
                createspeechprompt= form.prompt.data,
                createspeechresponse= speech_url
            )

    # Save the audio to a file (or send back audio URL if it's hosted)
   #audio_content = response['audio']  # Modify based on actual response format
   #audio_path = "output_audio.mp3"
   #with open(audio_path, "wb") as audio_file:
      # audio_file.write(audio_content)


    return render_template('create_speech.html', form=form)

