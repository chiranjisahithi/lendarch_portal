# 🚀 n8n Approval Portal

A simple Flask-based web portal for employees to review and approve/decline requests from n8n workflows.

## ✨ Features

- ✅ **Receive from n8n** - Webhooks receive pending approvals
- ✅ **Beautiful Portal** - Clean, modern UI for reviewing requests
- ✅ **Approve/Decline** - Simple buttons with optional comments
- ✅ **History Tracking** - See all approved/declined requests
- ✅ **Auto Callback** - Automatically resumes n8n workflows
- ✅ **Real-time Refresh** - Updates every 5 seconds
- ✅ **No Database** - Uses JSON files for storage
- ✅ **Hackathon Ready** - Deploy in minutes

## 🎯 How It Works

```
1. n8n sends HTTP POST with approval request
   ↓
2. Flask backend receives and stores in JSON
   ↓
3. Employee opens portal and sees pending approvals
   ↓
4. Employee clicks Approve or Decline
   ↓
5. Backend calls n8n callback with decision
   ↓
6. n8n resumes workflow and sends confirmation
```

## 📋 What You Need

- Python 3.8+
- Flask
- requests library
- n8n workflow configured

## ⚡ Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the App

```bash
python app.py
```

The portal will be available at: **http://localhost:5000**

### 3. Test with Sample Data

```bash
# Send a test approval request
curl -X POST http://localhost:5000/api/webhook \
  -H "Content-Type: application/json" \
  -d '{
    "id": "test-123",
    "from_email": "system@n8n",
    "subject": "Test Approval Request",
    "details": {
      "employee": "John Doe",
      "amount": 500,
      "description": "Team lunch"
    },
    "callback_url": "https://n8n.example.com/webhook/resume/..."
  }'
```

Then open http://localhost:5000 in your browser to see the request.

## 📡 n8n Workflow Setup

In your n8n workflow, add an **HTTP Request** node:

### Node Configuration

**Method:** POST  
**URL:** `https://your-backend.com/api/webhook`

**Body:**
```json
{
  "id": "{{ $execution.id }}",
  "from_email": "{{ $node.EmailTrigger.json.from }}",
  "subject": "{{ $node.EmailTrigger.json.subject }}",
  "details": {
    "employee": "{{ json.employee }}",
    "amount": "{{ json.amount }}",
    "description": "{{ json.description }}"
  },
  "callback_url": "{{ $env.N8N_CALLBACK_URL }}"
}
```

Then **wait** for the response in your workflow.

## 📚 API Endpoints

### Receive Approval Request
```
POST /api/webhook
```
Receives pending approval from n8n

**Request:**
```json
{
  "id": "unique-id",
  "from_email": "sender@company.com",
  "subject": "Approval Request",
  "details": { ... },
  "callback_url": "https://n8n.com/webhook/resume/..."
}
```

### Get Pending Approvals
```
GET /api/approvals/pending
```
Returns array of all pending approvals

### Get Approval History
```
GET /api/approvals/history
```
Returns array of approved/declined requests

### Approve Request
```
POST /api/approvals/<approval_id>/approve
```

**Request:**
```json
{
  "approved_by": "employee@company.com",
  "notes": "Looks good!"
}
```

### Decline Request
```
POST /api/approvals/<approval_id>/decline
```

**Request:**
```json
{
  "declined_by": "employee@company.com",
  "reason": "Does not meet requirements"
}
```

## 📁 File Structure

```
.
├── app.py                    # Flask backend
├── templates/
│   └── index.html           # Web portal
├── requirements.txt         # Dependencies
├── pending_approvals.json   # Pending (auto-created)
├── approved_history.json    # History (auto-created)
└── README.md               # This file
```

## 🚢 Deploy

### Option 1: Replit (Easiest)

1. Create new Replit
2. Upload files
3. Click "Run"
4. Share the URL

### Option 2: Railway.app

```bash
git init
git add .
git commit -m "n8n approval portal"
git push
```

Then connect on railway.app

### Option 3: Heroku

```bash
heroku create app-name
git push heroku main
```

### Option 4: Docker

```bash
docker build -t approval-portal .
docker run -p 5000:5000 approval-portal
```

## 🔧 Environment Variables

Optional - set these for production:

```
FLASK_ENV=production
FLASK_DEBUG=False
```

## 📊 Data Format

### Pending Approval
```json
{
  "id": "workflow-123",
  "timestamp": "2024-12-07T10:30:00",
  "from_email": "system@n8n",
  "subject": "Approval Request",
  "details": { ... },
  "callback_url": "https://...",
  "status": "pending",
  "approved_by": null,
  "decision_time": null,
  "decision": null
}
```

### Approved Item (in history)
```json
{
  "id": "workflow-123",
  "timestamp": "2024-12-07T10:30:00",
  "from_email": "system@n8n",
  "subject": "Approval Request",
  "details": { ... },
  "callback_url": "https://...",
  "status": "approved",
  "approved_by": "john@company.com",
  "decision_time": "2024-12-07T10:45:00",
  "decision": "approved",
  "notes": "Approved by John"
}
```

## 💡 Customization

### Change Portal Title
Edit `templates/index.html`, find `<h1>` tag:
```html
<h1>Your Custom Title</h1>
```

### Change Colors
Edit CSS in `templates/index.html`:
```css
/* Change primary color */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

### Add More Fields
In `app.py`, modify the approval structure:
```python
approval = {
    'id': data.get('id'),
    'timestamp': datetime.now().isoformat(),
    'custom_field': data.get('custom_field'),  # Add this
    # ... rest of fields
}
```

In `templates/index.html`, add to the approval display:
```html
<p><strong>Custom Field:</strong> ${approval.custom_field}</p>
```

## 🧪 Test Locally

**Terminal 1: Start the app**
```bash
python app.py
```

**Terminal 2: Send a test request**
```bash
curl -X POST http://localhost:5000/api/webhook \
  -H "Content-Type: application/json" \
  -d '{
    "id": "test-1",
    "subject": "Test",
    "details": {"test": "data"},
    "callback_url": "http://localhost:5000/api/test"
  }'
```

**Terminal 3: Open portal**
```bash
open http://localhost:5000
```

## 📞 Troubleshooting

### Portal shows "No pending approvals"
- Check that data was sent to `/api/webhook`
- Look at browser console (F12) for errors
- Check `pending_approvals.json` file

### Can't approve/decline
- Check browser console for errors
- Make sure callback_url is correct in the request
- Check app.py logs

### Port 5000 already in use
```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill -9

# Or use different port
python app.py --port 5001
```

### n8n not receiving callback
- Check that callback URL is correct
- Verify the POST is being made from app.py
- Check n8n webhook URL exists

## ✅ Hackathon Checklist

- [ ] Install requirements.txt
- [ ] Run `python app.py`
- [ ] Test portal at http://localhost:5000
- [ ] Configure n8n webhook to send to your backend
- [ ] Test sending approval from n8n
- [ ] Approve/decline from portal
- [ ] Verify n8n receives callback
- [ ] Deploy to Replit/Railway
- [ ] Get public URL
- [ ] Test from n8n
- [ ] Demo to judges! 🎉

## 🎯 What Happens

1. **n8n sends approval** → POST to `/api/webhook`
2. **App stores it** → Saved to `pending_approvals.json`
3. **Employee sees it** → Portal refreshes every 5 seconds
4. **Employee approves** → Click button, add notes
5. **App saves decision** → Moved to `approved_history.json`
6. **App calls n8n back** → POST to callback_url with decision
7. **n8n continues** → Workflow resumes, sends confirmation email

## 📝 Notes

- JSON files are auto-created on first run
- History is kept forever (delete `approved_history.json` to reset)
- Portal auto-refreshes every 5 seconds
- No database needed - simple and fast

## 🚀 Ready?

```bash
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000

Good luck with your hackathon! 🏆
