# 🎨 AI Image Generator

A web-based AI image generator that converts text descriptions into stunning images using Hugging Face's FLUX.1-schnell model.

![AI Image Generator](https://img.shields.io/badge/AI-Image%20Generator-blue)
![Python](https://img.shields.io/badge/Python-3.11-green)
![Flask](https://img.shields.io/badge/Flask-3.0-red)
![Vercel](https://img.shields.io/badge/Deployed%20on-Vercel-black)

## 🌐 Live Demo

**Visit:** [https://ai-img-gen.vercel.app](https://ai-img-gen.vercel.app)

## ✨ Features

- 🤖 **AI-Powered Generation**: Uses Hugging Face FLUX.1-schnell model
- ✨ **Smart Prompt Enhancement**: Automatically improves prompts for better results
- ⚡ **Fast Generation**: 5-15 seconds per image
- 🎨 **Beautiful UI**: Modern, responsive design
- 🌍 **Serverless Deployment**: Deployed on Vercel with global CDN
- 📱 **Mobile Friendly**: Works on all devices

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Hugging Face API key ([Get one here](https://huggingface.co/settings/tokens))

### Local Installation

1. **Clone the repository**
```bash
git clone https://github.com/loheesvarks/ai-img-gen.git
cd ai-img-gen
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**
```bash
# Create .env file or set environment variable
export HUGGINGFACE_API_KEY="your_api_key_here"
```

4. **Run the application**
```bash
python app.py
```

5. **Open your browser**
```
http://localhost:5000
```

## 📁 Project Structure

```
ai-image-generator/
├── api/
│   ├── index.py              # Vercel serverless function
│   └── requirements.txt      # API dependencies
├── static/
│   └── generated/            # Generated images (local only)
├── templates/
│   └── index.html            # Frontend UI
├── app.py                    # Flask application (local)
├── text_to_image.py          # AI generation logic
├── requirements.txt          # Python dependencies
├── pyproject.toml            # Project metadata
├── vercel.json               # Vercel configuration
└── README.md                 # This file
```

## 🛠️ Technology Stack

### Backend
- **Python 3.11**: Core programming language
- **Flask**: Web framework
- **Hugging Face Hub**: AI model API
- **Pillow**: Image processing

### Frontend
- **HTML5/CSS3**: Structure and styling
- **JavaScript**: Interactive functionality
- **Responsive Design**: Mobile-first approach

### Deployment
- **Vercel**: Serverless hosting
- **Git**: Version control

## 🎯 How It Works

1. **User Input**: User enters a text description
2. **Prompt Enhancement**: System automatically enhances the prompt with quality keywords
3. **API Call**: Request sent to Hugging Face API
4. **Image Generation**: FLUX.1-schnell model generates the image
5. **Display**: Image returned as base64 and displayed to user

### Example Flow

```
Input: "samosa"
↓
Enhanced: "samosa, highly detailed, high quality, professional photography"
↓
API Request to FLUX.1-schnell
↓
Generated Image (512x512 PNG)
```

## 🔑 Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `HUGGINGFACE_API_KEY` | Your Hugging Face API token | Yes |
| `VERCEL` | Set to "1" on Vercel deployment | Auto |

## 📝 API Endpoints

### `GET /`
Returns the main HTML page

### `POST /generate`
Generates an image from text prompt

**Request Body:**
```json
{
  "prompt": "a beautiful sunset",
  "enhance": true
}
```

**Response:**
```json
{
  "success": true,
  "image_data": "data:image/png;base64,...",
  "message": "Image generated successfully!",
  "original_prompt": "a beautiful sunset",
  "enhanced_prompt": "a beautiful sunset, highly detailed, high quality, professional photography"
}
```

## 🚀 Deployment

### Deploy to Vercel

1. **Fork this repository**

2. **Import to Vercel**
   - Go to [vercel.com](https://vercel.com)
   - Click "New Project"
   - Import your forked repository

3. **Add Environment Variable**
   - Go to Project Settings → Environment Variables
   - Add `HUGGINGFACE_API_KEY` with your API key
   - Select all environments (Production, Preview, Development)

4. **Deploy**
   - Vercel will automatically deploy your app
   - Your app will be live at `https://your-project.vercel.app`

### Deploy Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variable
export HUGGINGFACE_API_KEY="your_key_here"

# Run the app
python app.py
```

## 🎨 Usage Examples

### Example Prompts

1. **Food Photography**
   - "a plate of golden crispy samosas"
   - "South Indian dosa with chutney"

2. **Portraits**
   - "portrait of a famous actor"
   - "professional headshot"

3. **Landscapes**
   - "Taj Mahal at sunset"
   - "futuristic city with flying cars"

4. **Creative**
   - "astronaut riding a horse on the moon"
   - "house built entirely of samosas"

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Hugging Face](https://huggingface.co) for the amazing AI models
- [FLUX.1-schnell](https://huggingface.co/black-forest-labs/FLUX.1-schnell) for fast image generation
- [Vercel](https://vercel.com) for serverless hosting
- [Flask](https://flask.palletsprojects.com/) for the web framework

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

## 🔗 Links

- **Live Demo**: [https://ai-img-gen.vercel.app](https://ai-img-gen.vercel.app)
- **Hugging Face**: [https://huggingface.co](https://huggingface.co)
- **Documentation**: [View Docs](./DEPLOYMENT.md)

---

Made with ❤️ using AI and Python
