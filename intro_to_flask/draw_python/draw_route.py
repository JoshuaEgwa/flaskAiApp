import os
import openai
from markupsafe import escape
from intro_to_flask import app
import sys
from flask import render_template, request, Blueprint
from .draw_form import DrawmeForm

sys.dont_write_bytecode = True

draw_blueprint = Blueprint('drawme', __name__)

@draw_blueprint.route('/drawme', methods=['GET', 'POST'])
@app.route('/drawme', methods=['GET', 'POST'])
def drawme():
    form = DrawmeForm(request.form)
    
    if request.method == 'POST':
        if not form.validate():
            return render_template('drawme.html', form=form)
        else:
            # Original user prompt
            original_prompt = form.prompt.data

            # Step 1: Revise the prompt using GPT
            try:
                chat_response = openai.ChatCompletion.create(
                    model="gpt-4",  # You can downgrade to gpt-3.5-turbo if needed
                    messages=[
                        {"role": "system", "content": "You are a helpful assistant that improves image generation prompts for DALL·E."},
                        {"role": "user", "content": f"Revise the following prompt to be more vivid and detailed for DALL·E image generation: '{original_prompt}'"}
                    ]
                )
                revised_prompt = chat_response.choices[0].message.content.strip()
                print(f"Revised prompt: {revised_prompt}")  # Debugging: Print the revised prompt
            except Exception as e:
                revised_prompt = original_prompt  # Fallback
                print(f"Error during prompt revision: {e}")

            # Step 2: Generate image from revised prompt
            try:
                image_response = openai.Image.create(
                    model="dall-e-3",
                    prompt=revised_prompt,
                    size="1024x1024",
                    n=1,
                )
                display_image_url = image_response['data'][0]['url']
                print(f"Generated image URL: {display_image_url}")  # Debugging: Print the image URL
            except Exception as e:
                display_image_url = None
                print(f"Error generating image: {e}")

            return render_template(
                'drawme.html',
                draw_me_prompt=original_prompt,
                revised_prompt=revised_prompt,
                draw_me_response=display_image_url,
                success=True,
                form=form
            )

    elif request.method == 'GET':
        return render_template('drawme.html', form=form)