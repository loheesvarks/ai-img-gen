import os
from huggingface_hub import InferenceClient
from PIL import Image

class TextToImageGenerator:
    def __init__(self, api_key=None):
        """Initialize with Hugging Face API."""
        self.api_key = os.getenv("HUGGINGFACE_API_KEY")
        if self.api_key:
            # Initialize without provider - will try different ones
            self.client = InferenceClient(api_key=self.api_key)
            print("✓ Hugging Face API initialized!")
        else:
            print("⚠️ No API key found!")
            self.client = None
    
    def enhance_prompt(self, prompt):
        """Enhance the prompt."""
        enhanced = prompt.strip()
        quality_terms = ["high quality", "detailed", "4k", "8k", "photorealistic", "professional"]
        has_quality = any(term in enhanced.lower() for term in quality_terms)
        
        if not has_quality:
            enhanced += ", highly detailed, high quality, professional photography"
        
        return enhanced
    
    def generate(self, prompt, output_path="generated_image.png", enhance=True):
        """Generate image using Hugging Face Inference API."""
        if not self.client:
            print("❌ No API client!")
            return None
            
        if enhance:
            original_prompt = prompt
            prompt = self.enhance_prompt(prompt)
            print(f"\n🎨 Original: '{original_prompt}'")
            print(f"✨ Enhanced: '{prompt}'")
        else:
            print(f"\n🎨 Prompt: '{prompt}'")
        
        print("⏳ Generating...")
        
        # Try models that might work with free tier
        models_to_try = [
            ("black-forest-labs/FLUX.1-schnell", None),  # Schnell is faster/free version
            ("stabilityai/stable-diffusion-xl-base-1.0", None),
            ("CompVis/stable-diffusion-v1-4", None),
        ]
        
        for model, provider in models_to_try:
            try:
                print(f"🔄 Trying {model}")
                
                # Try with the model
                image = self.client.text_to_image(
                    prompt=prompt,
                    model=model
                )
                
                image.save(output_path)
                print(f"✓ Saved to {output_path}")
                print(f"🎯 Model: {model}")
                return image
                    
            except Exception as e:
                error_msg = str(e)[:300] if str(e) else repr(e)
                print(f"   ⚠️ {error_msg}")
                continue
        
        print("❌ All models failed.")
        print("💡 Note: Free tier may be limited. Consider using paid providers.")
        return None

if __name__ == "__main__":
    print("=" * 60)
    print("   TEXT-TO-IMAGE GENERATOR")
    print("=" * 60)
    
    generator = TextToImageGenerator()
    prompt = input("\n📝 Enter your image description: ")
    output_file = "generated_image.png"
    
    result = generator.generate(prompt, output_file)
    
    if result:
        print(f"\n✨ Done! Check {output_file}")
    else:
        print("\n❌ Failed to generate image.")
