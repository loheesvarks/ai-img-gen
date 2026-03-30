from flask import Flask, render_template, request, jsonify
import sys
import os

# Add parent directory to path
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)

try:
    from text_to_image import TextToImageGenerator
except ImportError as e:
    print(f"Import error: {e}")
    TextToImageGenerator = None

from datetime import datetime

app = Flask(__name__, 
            template_folder=os.path.join(parent_dir, 'templates'),
            static_folder=os.path.join(parent_dir, 'static'))

# Set environment variable
os.environ["VERCEL"] = "1"
HUGGINGFACE_API_KEY = os.environ.get("HUGGINGFACE_API_KEY")
os.environ["HUGGINGFACE_API_KEY"] = HUGGINGFACE_API_KEY

# Initialize generator
generator = None
if TextToImageGenerator:
    try:
        generator = TextToImageGenerator()
    except Exception as e:
        print(f"Generator init error: {e}")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    try:
        if not generator:
            return jsonify({'error': 'Generator not initialized'}), 500
            
        data = request.get_json()
        prompt = data.get('prompt', '')
        enhance = data.get('enhance', True)
        
        if not prompt:
            return jsonify({'error': 'Please enter a description'}), 400
        
        # Generate unique filename
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'generated_{timestamp}.png'
        
        # Use /tmp for Vercel
        output_dir = '/tmp/generated'
        os.makedirs(output_dir, exist_ok=True)
        filepath = os.path.join(output_dir, filename)
        
        # Get enhanced prompt
        enhanced_prompt = generator.enhance_prompt(prompt) if enhance else prompt
        
        # Generate image
        result = generator.generate(prompt, filepath, enhance=enhance)
        
        if result:
            # Return image as base64
            import base64
            with open(filepath, 'rb') as f:
                img_data = base64.b64encode(f.read()).decode()
            return jsonify({
                'success': True,
                'image_data': f'data:image/png;base64,{img_data}',
                'message': 'Image generated successfully!',
                'original_prompt': prompt,
                'enhanced_prompt': enhanced_prompt if enhance else None
            })
        else:
            return jsonify({'error': 'Failed to generate image'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# For Vercel
app = app
