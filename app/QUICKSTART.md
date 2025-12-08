# ⚡ n8n Approval Portal - Quick Start

**Get it running in 3 minutes!**

## 📦 What You Get

A web portal where employees can:
- ✅ See pending approvals from n8n
- ✅ Review request details
- ✅ Approve or decline with comments
- ✅ See approval history

## 🚀 Start Now

### 1. Install
```bash
pip install -r requirements.txt
```

### 2. Run
```bash
python app.py
```

### 3. Open Portal
```
http://localhost:5000
```

**That's it!** You're running. 🎉

## 📡 Connect to n8n

In your n8n workflow, send a POST to:
```
http://localhost:5000/api/webhook
```

With this JSON:
```json
{
  "id": "unique-request-id",
  "from_email": "sender@company.com",
  "subject": "Approval Request Title",
  "details": {
    "employee": "John Doe",
    "amount": 500,
    "description": "Expense details"
  },
  "callback_url": "https://n8n.com/webhook/resume/your-webhook-id"
}
```

## 🧪 Test It

### Send Test Request
```bash
curl -X POST http://localhost:5000/api/webhook \
  -H "Content-Type: application/json" \
  -d '{
    "id": "test-1",
    "subject": "Test Request",
    "details": {"test": "data"},
    "callback_url": "http://localhost:5000/api/test"
  }'
```

### Check Portal
```
http://localhost:5000
```

You should see the test request!

## 📁 Files Created

```
.
├── app.py                      # Backend
├── templates/index.html        # Portal
├── requirements.txt            # Dependencies
├── pending_approvals.json      # Auto-created
├── approved_history.json       # Auto-created
└── README.md                   # Full guide
```

## 🚢 Deploy (Pick One)

### Replit
1. Create Replit
2. Upload files
3. Click "Run"
4. Share URL

### Railway
```bash
git push
# Connect on railway.app
```

### Heroku
```bash
heroku create
git push heroku main
```

## 🔗 API Quick Reference

```
POST   /api/webhook                    # n8n sends approval here
GET    /api/approvals/pending          # Get pending list
GET    /api/approvals/history          # Get history
POST   /api/approvals/<id>/approve     # Approve with notes
POST   /api/approvals/<id>/decline     # Decline with reason
GET    /api/status                     # Health check
```

## 💾 Data Storage

- **pending_approvals.json** - Waiting for review
- **approved_history.json** - All approved/declined

Delete them to reset.

## ⚠️ Troubleshooting

**"No pending approvals"?**
- Send test request with curl (see above)
- Check browser console (F12)

**Portal won't load?**
- Make sure Flask is running
- Check http://localhost:5000
- Look at terminal for errors

**Port 5000 in use?**
```bash
lsof -ti:5000 | xargs kill -9
```

## ✅ Next Steps

1. Run the app locally
2. Test with curl command above
3. See request in portal
4. Click Approve
5. Enter your name/email
6. Boom! Approved! ✅

## 🎓 How It Works

```
n8n sends HTTP POST
      ↓
Flask receives and stores
      ↓
Portal displays (auto-refresh)
      ↓
Employee clicks Approve/Decline
      ↓
Flask calls n8n callback
      ↓
n8n resumes and completes
```

## 📞 Need Help?

See `README.md` for complete documentation.

---

**Ready?**
```bash
python app.py
```

Then visit: http://localhost:5000

Good luck! 🚀

