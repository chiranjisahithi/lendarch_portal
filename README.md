# 🏦 LENDARCH - Loan Approval Portal

A professional, production-ready loan approval management system for automating loan application reviews and routing through n8n workflows.

## ✨ Features

- ✅ **Beautiful Portal UI** - Professional, modern interface
- ✅ **Loan Application Cards** - Clear display of all loan details
- ✅ **Applicant Information** - Name, credit score, contact info
- ✅ **Loan Details** - Amount, term, rate, monthly payments
- ✅ **Financial Profile** - Income, DTI ratio, employment status
- ✅ **Risk Assessment** - Default risk, fraud detection scores
- ✅ **Verification Checklist** - Track document verification status
- ✅ **Detailed Modal** - Full loan application details
- ✅ **Approval Conditions** - Conditional approval with requirements
- ✅ **Decision History** - Timeline of approved/denied applications
- ✅ **Real-time Stats** - Dashboard with key metrics
- ✅ **n8n Integration** - Webhook-based workflow integration
- ✅ **Toast Notifications** - User feedback for actions
- ✅ **Responsive Design** - Works on desktop, tablet, mobile

## 🎯 How It Works

```
1. n8n sends loan application via HTTP webhook
   ↓
2. Flask backend receives and stores application
   ↓
3. Portal displays pending loan for review
   ↓
4. Loan officer reviews full details
   ↓
5. Loan officer approves/denies with notes
   ↓
6. Backend calls n8n callback with decision
   ↓
7. n8n completes workflow (sends confirmation, updates systems)
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Flask
- requests library

### Installation

```bash
pip install -r requirements.txt
```

### Run

```bash
python app.py
```

Portal: **http://localhost:5050**  
Webhook: **POST http://localhost:5050/api/webhook**

## 📡 n8n Integration

### 1. Create HTTP Request Node in n8n

**Method:** POST  
**URL:** `https://your-backend.com/api/webhook`

**Body:**
```json
{
  "id": "LA-2024-001234",
  "applicant": {
    "name": "John Smith",
    "email": "john@email.com",
    "phone": "+1-555-123-4567",
    "credit_score": 750
  },
  "loan": {
    "type": "Personal Loan",
    "amount": 50000,
    "term_months": 60,
    "interest_rate": 8.5,
    "monthly_payment": 990.11
  },
  "financial": {
    "annual_income": 120000,
    "debt_to_income": 0.25,
    "employment_status": "Employed",
    "employment_years": 5,
    "bank_balance": 25000
  },
  "verification": {
    "id_verified": true,
    "income_verified": true,
    "bank_statements": true,
    "tax_returns": true,
    "employment_letter": false
  },
  "risk": {
    "default_risk": "LOW",
    "fraud_score": 0.2,
    "recommendation": "APPROVE"
  },
  "callback_url": "https://n8n.com/webhook/resume/abc123..."
}
```

### 2. Loan Officer Reviews & Decides

Officer opens portal → Reviews loan → Approves or denies

### 3. n8n Resumes Workflow

Backend automatically calls callback with decision → Workflow continues

## 📊 Dashboard Elements

### Metrics
- **Pending Applications** - Loans awaiting review
- **Total Approved** - Total loan volume approved
- **Pending Volume** - Total amount waiting for approval

### Loan Card Shows
- Application ID
- Risk Level badge
- Applicant name & credit score
- Loan type & amount
- Term & interest rate
- Monthly payment
- DTI ratio

### Detail Modal Shows
- Full applicant information
- Complete loan terms
- Financial profile
- Document verification status
- Risk assessment with visual bars
- AI recommendation

## 🎨 Professional UI

- **Color Scheme**: Navy blue primary, gold accents
- **Responsive**: Desktop, tablet, mobile optimized
- **Accessibility**: ARIA labels, good contrast
- **Performance**: Fast loading, smooth animations
- **Modern**: Gradient backgrounds, card-based layout

## 📡 API Endpoints

### Receive Application
```
POST /api/webhook
```
n8n sends pending loan application

### Get Pending Loans
```
GET /api/loans/pending
```
Returns all pending applications

### Get Application Details
```
GET /api/loans/<loan_id>
```
Returns full details of specific loan

### Approve Loan
```
POST /api/loans/<loan_id>/approve
```
**Body:**
```json
{
  "approved_by": "Jane Manager",
  "notes": "Strong profile",
  "conditions": ["Employment letter required"]
}
```

### Deny Loan
```
POST /api/loans/<loan_id>/deny
```
**Body:**
```json
{
  "denied_by": "Bob Supervisor",
  "reason": "Debt-to-income ratio too high"
}
```

### Get History
```
GET /api/loans/history
```
Returns all approved/denied loans

### Get Statistics
```
GET /api/stats
```
Returns dashboard metrics

## 💾 Data Storage

- **pending_loans.json** - Applications awaiting review
- **loan_history.json** - All approved/denied applications

Delete to reset data.

## 🧪 Test Locally

```bash
# Terminal 1: Start Flask
python app.py

# Terminal 2: Send test application
curl -X POST http://localhost:5050/api/webhook \
  -H "Content-Type: application/json" \
  -d '{
    "id": "LA-2024-000001",
    "applicant": {
      "name": "John Smith",
      "email": "john@example.com",
      "phone": "+1-555-123-4567",
      "credit_score": 750
    },
    "loan": {
      "type": "Personal Loan",
      "amount": 50000,
      "term_months": 60,
      "interest_rate": 8.5,
      "monthly_payment": 990.11
    },
    "financial": {
      "annual_income": 120000,
      "debt_to_income": 0.25,
      "employment_status": "Employed",
      "employment_years": 5,
      "bank_balance": 25000
    },
    "verification": {
      "id_verified": true,
      "income_verified": true,
      "bank_statements": true,
      "tax_returns": true,
      "employment_letter": false
    },
    "risk": {
      "default_risk": "LOW",
      "fraud_score": 0.2,
      "recommendation": "APPROVE"
    },
    "callback_url": "http://localhost:5050/api/test"
  }'
```

Then open **http://localhost:5050** to see the application in the portal!

## 🚢 Deployment

### Replit
1. Create new Replit
2. Upload files
3. Click "Run"
4. Give n8n the public URL

### Railway.app
```bash
git push
# Connect on railway.app
```

### Heroku
```bash
heroku create app-name
git push heroku main
```

## 📁 File Structure

```
.
├── app.py                      # Flask backend (400+ lines)
├── templates/
│   └── index.html             # Lendarch portal UI (800+ lines)
├── requirements.txt           # Dependencies
├── pending_loans.json         # Auto-created storage
├── loan_history.json          # Auto-created storage
└── README.md                  # This file
```

## 🔧 Customization

### Change Colors
Edit CSS in `templates/index.html`:
```css
:root {
    --primary: #1E3A5F;        /* Navy blue */
    --secondary: #FFB800;      /* Gold */
    --success: #22C55E;        /* Green */
    --danger: #EF4444;         /* Red */
}
```

### Add Form Fields
1. Update `app.py` to accept new fields in webhook
2. Update `templates/index.html` to display new fields
3. Update modal to show new information

### Change Port
In `app.py`, last line:
```python
app.run(debug=True, host='0.0.0.0', port=5050)
```

## 🐛 Troubleshooting

**Portal not loading?**
- Make sure Flask is running: `python app.py`
- Check http://localhost:5050

**No pending applications?**
- Send test request with curl (see test section)
- Check browser console (F12) for errors

**Callback not working?**
- Verify callback URL is correct
- Check Flask logs for errors
- Ensure n8n webhook is expecting POST request

**Port 5050 in use?**
```bash
lsof -ti:5050 | xargs kill -9
# Or use different port in app.py
```

## 📝 Notes

- ✅ No database setup needed (uses JSON files)
- ✅ Production ready with proper error handling
- ✅ Fully responsive on all devices
- ✅ Real-time statistics dashboard
- ✅ Professional UI/UX design
- ✅ Easy n8n integration

## 🎯 Hackathon Checklist

- [ ] Install requirements.txt
- [ ] Run `python app.py`
- [ ] Test with curl command
- [ ] See application in portal
- [ ] Click approve/deny
- [ ] Check history
- [ ] Deploy to Replit
- [ ] Configure n8n webhook
- [ ] Test full workflow
- [ ] Demo to judges! 🏆

---

**Ready to launch?**
```bash
python app.py
```

Then visit: **http://localhost:5050**

Good luck with your hackathon! 🚀
