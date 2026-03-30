from flask import Flask, render_template, request, send_file, jsonify
from text_to_image import TextToImageGenerator
import os
from datetime import datetime

app = Flask(__name__)

# Set your API keys here - use environment variable for production
HUGGINGFACE_API_KEY = os.environ.get("HUGGINGFACE_API_KEY")
os.environ["HUGGINGFACE_API_KEY"] = HUGGINGFACE_API_KEY

# Create output folder for generated images (use /tmp for Vercel)
output_dir = '/tmp/generated' if os.environ.get('VERCEL') else 'static/generated'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Initialize generator
generator = TextToImageGenerator()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    try:
        data = request.get_json()
        prompt = data.get('prompt', '')
        enhance = data.get('enhance', True)  # Enable enhancement by default
        
        if not prompt:
            return jsonify({'error': 'Please enter a description'}), 400
        
        # Generate unique filename
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'generated_{timestamp}.png'
        
        # Use /tmp for Vercel, static/generated for local
        output_dir = '/tmp/generated' if os.environ.get('VERCEL') else 'static/generated'
        filepath = os.path.join(output_dir, filename)
        
        # Get enhanced prompt for display
        enhanced_prompt = generator.enhance_prompt(prompt) if enhance else prompt
        
        # Generate image with enhancement
        result = generator.generate(prompt, filepath, enhance=enhance)
        
        if result:
            # For Vercel, we need to return the image as base64
            if os.environ.get('VERCEL'):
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
                return jsonify({
                    'success': True,
                    'image_url': f'/static/generated/{filename}',
                    'message': 'Image generated successfully!',
                    'original_prompt': prompt,
                    'enhanced_prompt': enhanced_prompt if enhance else None
                })
        else:
            return jsonify({
                'error': 'Failed to generate image. The model might be loading. Please try again in 30 seconds.'
            }), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("=" * 60)
    print("   TEXT-TO-IMAGE WEB APP")
    print("=" * 60)
    print("\n🌐 Starting web server...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("⏹️  Press Ctrl+C to stop the server\n")
    app.run(debug=False, host='0.0.0.0', port=5000)
