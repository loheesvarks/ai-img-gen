# Push to GitHub Instructions

After creating your repository on GitHub, run these commands:

```bash
# Add GitHub as remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/ai-image-generator.git

# Rename branch to main
git branch -M main

# Push to GitHub
git push -u origin main
```

Your code will be on GitHub without affecting the Vercel deployment!

## Verify

After pushing, visit:
https://github.com/YOUR_USERNAME/ai-image-generator

You should see all your files there.

## Note

- Vercel deployment is NOT affected
- Your app will continue running at: https://ai-img-gen.vercel.app
- You can now share your GitHub repo link in your PPT!
