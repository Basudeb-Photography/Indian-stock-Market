# 🚀 Deployment Guide: Indian Stock Predictor

This project is fully prepared for deployment to **Vercel** via its Container Functions runtime (`Dockerfile.vercel`).

---

## Option 1: Deploy to Vercel (via GitHub - Recommended)

Vercel automatically detects `Dockerfile.vercel` and deploys your Streamlit app as an OCI-compatible container image on port 80.

### Step 1: Initialize Git and Push to GitHub
Run the following in PowerShell from your project directory (`C:\Users\ADMIN\.gemini\antigravity\scratch\indian-stock-predictor`):

```powershell
git init
git add .
git commit -m "Initial commit of Indian Stock Predictor"
git branch -M main
```

Create a new repository on your [GitHub](https://github.com/new), then link and push:
```powershell
git remote add origin https://github.com/YOUR_USERNAME/indian-stock-predictor.git
git push -u origin main
```

### Step 2: Import Project on Vercel
1. Log in to [Vercel Dashboard](https://vercel.com/dashboard).
2. Click **Add New...** → **Project**.
3. Select your GitHub repository (`indian-stock-predictor`).
4. Vercel will automatically detect `Dockerfile.vercel`.
5. Click **Deploy**.

---

## Option 2: Deploy to Vercel via CLI
If you have Node.js installed on your machine:

```powershell
npm install -g vercel
vercel login
vercel
```
Follow the interactive prompts and select default options.

---

## Option 3: Streamlit Community Cloud (100% Free Dedicated Streamlit Host)
If you prefer a 1-click host designed specifically for Streamlit's stateful WebSocket engine:
1. Push your code to GitHub (as shown in Step 1 above).
2. Go to [share.streamlit.io](https://share.streamlit.io/).
3. Click **New app** → Select your repository, branch (`main`), and main file path (`app.py`).
4. Click **Deploy!**
