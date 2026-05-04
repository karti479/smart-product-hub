# 🌐 Public Access Guide

Make your Smart Product Knowledge Hub accessible to anyone!

---

## 🚀 Option 1: Local Network (Easiest)

Share with people on your network (same WiFi/LAN).

### Step 1: Start Backend (Listen on All IPs)
```bash
cd backend
python -m venv venv
source venv/bin/activate  # venv\Scripts\activate on Windows
pip install -r requirements.txt

# Listen on 0.0.0.0 (all network interfaces)
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

**Output should show:**
```
Uvicorn running on http://0.0.0.0:8000
```

### Step 2: Find Your Machine's IP Address

**On Windows:**
```powershell
ipconfig
# Look for "IPv4 Address" under your network connection (usually 192.168.x.x)
```

**On Mac/Linux:**
```bash
ifconfig
# Look for inet (usually 192.168.x.x)
```

Example: `192.168.1.100`

### Step 3: Update Frontend Configuration

Edit `frontend/.env`:
```
REACT_APP_API_URL=http://192.168.1.100:8000
```

Replace `192.168.1.100` with your actual IP.

### Step 4: Start Frontend
```bash
cd frontend
npm install  # if not done
npm start
```

### Step 5: Share Access

**Give people this URL:**
```
http://your-machine-ip:3000
```

Example: `http://192.168.1.100:3000`

**They open it on their browser** → instant access!

---

## 🌍 Option 2: Internet Access (Advanced)

Make your app accessible anywhere on the internet.

### Using ngrok (Easiest)

1. **Download ngrok**: https://ngrok.com/download

2. **Start your app**:
   ```bash
   cd backend
   python -m uvicorn main:app --host 127.0.0.1 --port 8000
   ```

3. **Create tunnel** (new terminal):
   ```bash
   ngrok http 8000
   ```

4. **Copy the URL** (looks like `https://abc123.ngrok.io`)

5. **Update frontend .env**:
   ```
   REACT_APP_API_URL=https://abc123.ngrok.io
   ```

6. **Start frontend**:
   ```bash
   cd frontend
   npm start
   ```

7. **Share the frontend URL** with anyone!

---

## 🔒 Option 3: Production Deployment

For serious, always-online access.

### Using Heroku (Free tier available)

**Backend Deployment:**
```bash
# Install Heroku CLI
# Create account at heroku.com
heroku create smart-product-hub-karti479

# Set API key
heroku config:set ANTHROPIC_API_KEY=sk-ant-your-key

# Deploy
git push heroku main
```

**Frontend Deployment:**
```bash
# Update .env
REACT_APP_API_URL=https://smart-product-hub-karti479.herokuapp.com

# Build
npm run build

# Deploy to Vercel, Netlify, or GitHub Pages
```

### Using AWS

- EC2: Run app on server
- CloudFront: CDN for static frontend
- ALB: Load balancing
- RDS: Database

---

## 📋 Configuration Summary

| Setup | Backend URL | Frontend Access | Speed | Cost |
|-------|------------|-----------------|-------|------|
| **Local (Laptop)** | localhost:8000 | localhost:3000 | Fast | Free |
| **Local Network** | 192.168.x.x:8000 | 192.168.x.x:3000 | Fast | Free |
| **ngrok** | ngrok URL | ngrok Frontend | Medium | Free |
| **Heroku** | herokuapp.com | herokuapp.com | Slow* | Free/Paid |
| **AWS** | AWS URL | CloudFront | Very Fast | Varies |

*Free tier might sleep

---

## ✅ Testing Accessibility

### Test Backend
```bash
curl http://192.168.1.100:8000/health
# Should return: {"status": "healthy", ...}
```

### Test Frontend
1. Open browser
2. Go to: http://192.168.1.100:3000
3. Try a search
4. Should work!

### Test from Different Machine
1. Go to: http://your-ip:3000
2. Same functionality
3. Uses your backend

---

## 🎯 For Interviews/Demo

**Best practice:**
1. Run backend on `0.0.0.0:8000`
2. Run frontend on `localhost:3000`
3. Have ngrok running for web demo
4. Share ngrok URL if remote

**Command to run everything:**
```bash
# Terminal 1: Backend
cd backend && python -m venv venv && source venv/bin/activate && pip install -r requirements.txt && python -m uvicorn main:app --host 0.0.0.0 --port 8000

# Terminal 2: Frontend
cd frontend && npm install && npm start

# Terminal 3: Expose (optional)
ngrok http 3000
```

---

## 🔐 Security Notes

**For demos/presentations:**
- ✅ Safe to use local network
- ✅ Safe with ngrok
- ✅ Always use HTTPS for internet

**For production:**
- [ ] Enable authentication
- [ ] Restrict CORS origins
- [ ] Use API keys
- [ ] Enable HTTPS
- [ ] Add rate limiting
- [ ] Validate all inputs

---

## 📱 Mobile/Tablet Access

Once running on local network:
1. Open browser on mobile
2. Go to: http://192.168.1.100:3000
3. Full functionality!

---

## 🐛 Troubleshooting

### "Connection refused"
- Backend not running? Start with: `python -m uvicorn main:app --host 0.0.0.0 --port 8000`
- Firewall blocking? Check Windows Firewall settings
- Wrong IP? Verify with `ipconfig`

### "CORS error"
- Check `backend/config.py` has `ALLOWED_ORIGINS: list = ["*"]`
- Restart backend

### "Frontend won't load API"
- Check `.env` has correct backend URL
- Check backend is actually running
- Network connectivity? Test with ping

### "Works locally but not from other machine"
- Make sure using 0.0.0.0 not localhost
- Check IP address is correct
- Check firewall allows port 8000 and 3000

---

## 🎉 Success!

Your app is now accessible to anyone on:
```
http://your-ip:3000
```

Perfect for:
- ✅ Portfolio demos
- ✅ Interview presentations  
- ✅ Sharing with team
- ✅ Collecting feedback

**Next:** Push to GitHub and include this setup in your portfolio! 🚀

