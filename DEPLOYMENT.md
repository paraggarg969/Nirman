# Deployment Guide - Nirmaan AI Communication Skills Analyzer

This document provides detailed steps to deploy the application on your local server or cloud platform.

## Table of Contents

1. [Local Deployment](#local-deployment)
2. [Windows Deployment](#windows-deployment)
3. [Linux/Mac Deployment](#linuxmac-deployment)
4. [Cloud Deployment Options](#cloud-deployment-options)
5. [Troubleshooting](#troubleshooting)

---

## Local Deployment

### Prerequisites

Before starting, ensure you have:
- Python 3.8 or higher installed
- pip (Python package manager)
- Internet connection (for downloading dependencies and NLTK data)

### Step 1: Verify Python Installation

Open your terminal/command prompt and verify Python is installed:

```bash
python --version
# or
python3 --version
```

You should see Python 3.8 or higher. If not, download and install Python from [python.org](https://www.python.org/downloads/).

### Step 2: Navigate to Project Directory

```bash
cd "D:\munjal CSE\company\Nirmaan code"
```

### Step 3: Create Virtual Environment (Recommended)

Creating a virtual environment isolates project dependencies:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` prefix in your terminal prompt.

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- flask-cors (CORS support)
- nltk (Natural Language Toolkit)
- language-tool-python (grammar checking)

**Note**: First-time installation may take a few minutes as NLTK data and LanguageTool models are downloaded.

### Step 5: Run the Application

```bash
python app.py
```

You should see output similar to:
```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

### Step 6: Access the Application

Open your web browser and navigate to:
```
http://localhost:5000
```

The application should now be running!

---

## Windows Deployment

### Option 1: Command Prompt

1. Open **Command Prompt** (cmd) or **PowerShell**
2. Navigate to project directory:
   ```cmd
   cd "D:\munjal CSE\company\Nirmaan code"
   ```
3. Activate virtual environment (if created):
   ```cmd
   venv\Scripts\activate
   ```
4. Install dependencies:
   ```cmd
   pip install -r requirements.txt
   ```
5. Run the application:
   ```cmd
   python app.py
   ```

### Option 2: Using Windows Terminal

1. Open **Windows Terminal**
2. Follow the same steps as Command Prompt

### Option 3: Run as Background Service (Windows)

To run the application in the background:

1. Create a batch file `start_server.bat`:
   ```batch
   @echo off
   cd /d "D:\munjal CSE\company\Nirmaan code"
   venv\Scripts\activate
   python app.py
   pause
   ```

2. Double-click the batch file to start the server

---

## Linux/Mac Deployment

### Step 1: Open Terminal

Open your terminal application.

### Step 2: Navigate to Project

```bash
cd "/path/to/Nirmaan code"
```

### Step 3: Create and Activate Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run Application

```bash
python app.py
```

### Running in Background (Linux/Mac)

To run the application in the background:

```bash
nohup python app.py > app.log 2>&1 &
```

To stop the background process:
```bash
pkill -f app.py
```

---

## Cloud Deployment Options

### Option 1: Heroku (Free Tier Available)

1. **Install Heroku CLI**: Download from [heroku.com](https://devcenter.heroku.com/articles/heroku-cli)

2. **Create Heroku App**:
   ```bash
   heroku login
   heroku create nirmaan-ai-analyzer
   ```

3. **Create Procfile** (create new file `Procfile`):
   ```
   web: python app.py
   ```

4. **Update app.py** for production:
   ```python
   if __name__ == '__main__':
       port = int(os.environ.get('PORT', 5000))
       app.run(host='0.0.0.0', port=port, debug=False)
   ```

5. **Deploy**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push heroku main
   ```

### Option 2: AWS EC2 (Free Tier Available)

1. **Launch EC2 Instance**:
   - Choose Ubuntu Server
   - Configure security group to allow HTTP (port 80) and custom TCP (port 5000)

2. **Connect via SSH**:
   ```bash
   ssh -i your-key.pem ubuntu@your-ec2-ip
   ```

3. **Install Dependencies**:
   ```bash
   sudo apt update
   sudo apt install python3-pip python3-venv -y
   ```

4. **Upload Project Files** (use SCP or Git):
   ```bash
   scp -r "Nirmaan code" ubuntu@your-ec2-ip:~/
   ```

5. **Run Application**:
   ```bash
   cd "Nirmaan code"
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   python app.py
   ```

### Option 3: PythonAnywhere (Free Tier Available)

1. **Sign up** at [pythonanywhere.com](https://www.pythonanywhere.com)

2. **Upload Files**:
   - Use the Files tab to upload your project files

3. **Open Bash Console**:
   - Install dependencies:
     ```bash
     pip3.10 install --user -r requirements.txt
     ```

4. **Create Web App**:
   - Go to Web tab
   - Create new web app
   - Point to your `app.py` file

### Option 4: Railway (Free Tier Available)

1. **Sign up** at [railway.app](https://railway.app)

2. **Connect GitHub Repository**:
   - Link your GitHub repo

3. **Configure Build**:
   - Railway will auto-detect Python
   - Add build command: `pip install -r requirements.txt`
   - Add start command: `python app.py`

4. **Deploy**:
   - Railway will automatically deploy on push

---

## Production Deployment with Gunicorn

For production, use a proper WSGI server like Gunicorn:

### Install Gunicorn

```bash
pip install gunicorn
```

### Update requirements.txt

Add:
```
gunicorn==21.2.0
```

### Run with Gunicorn

**Linux/Mac:**
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

**Windows:**
Gunicorn doesn't work on Windows. Use Waitress instead:
```bash
pip install waitress
waitress-serve --host=0.0.0.0 --port=5000 app:app
```

---

## Troubleshooting

### Issue: Port 5000 Already in Use

**Solution**: Change the port in `app.py`:
```python
app.run(host='0.0.0.0', port=5001, debug=True)
```

Then access at `http://localhost:5001`

### Issue: NLTK Data Not Downloading

**Solution**: Manually download NLTK data:
```python
import nltk
nltk.download('punkt')
nltk.download('vader_lexicon')
nltk.download('stopwords')
```

### Issue: LanguageTool Connection/Download Error

**Symptoms**: Console shows `File is not a zip file`, `Upgrade Required`, or grammar score always reports a warning.

**Solution**:
- The app now automatically:
  - Attempts to run the local LanguageTool bundle.
  - Falls back to the public API if the local bundle fails.
  - Disables grammar scoring (neutral score) if both options fail.
- To retry a fresh local download, delete the cache folders (`C:\Users\<you>\.cache\language_tool*` on Windows or `~/.cache/language_tool*` on Linux/Mac) and rerun `python app.py`.
- If your network blocks the public API, the app will still run but grammar feedback will mention that the checker is unavailable.

### Issue: Module Not Found Error

**Solution**: 
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.8+)

### Issue: CORS Errors in Browser

**Solution**: 
- Ensure `flask-cors` is installed
- Check that `CORS(app)` is in `app.py`
- Verify API URL in `static/script.js` matches your server

### Issue: File Upload Not Working

**Solution**:
- Check browser console for errors
- Ensure file is `.txt` format
- Verify file size is reasonable (< 1MB)

---

## Testing the Deployment

After deployment, test the application:

1. **Health Check**:
   ```bash
   curl http://localhost:5000/api/health
   ```
   Should return: `{"status":"healthy"}`

2. **Test Scoring**:
   ```bash
   curl -X POST http://localhost:5000/api/score \
     -H "Content-Type: application/json" \
     -d '{"transcript":"Hello, my name is John. I am 15 years old."}'
   ```

3. **Web Interface**: Open `http://localhost:5000` in browser and test with sample text

---

## Security Considerations

For production deployment:

1. **Disable Debug Mode**:
   ```python
   app.run(host='0.0.0.0', port=5000, debug=False)
   ```

2. **Use Environment Variables** for sensitive data

3. **Implement Rate Limiting** to prevent abuse

4. **Add Authentication** if needed

5. **Use HTTPS** with SSL certificates

---

## Monitoring

To monitor the application:

1. **Check Logs**: Application logs are printed to console
2. **Health Endpoint**: Use `/api/health` for monitoring
3. **Error Tracking**: Implement error tracking (e.g., Sentry) for production

---

## Support

For deployment issues:
1. Check the troubleshooting section
2. Review application logs
3. Verify all dependencies are installed
4. Ensure Python version is compatible

---

**Last Updated**: 2024
**Version**: 1.0


