# ⚡ LENDARCH Portal - 3 Minute Quick Start

## What You Get

🏦 Professional loan approval portal where:
- Loan officers review pending applications
- See applicant info, credit scores, financials
- Risk assessment with fraud detection
- Approve or deny with conditions
- Track approval history

## 🚀 Start in 3 Steps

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
http://localhost:5050
```

**Done!** ✅

## 🧪 See It In Action

Send a test loan application:

```bash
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

Then refresh the portal - you'll see the loan!

## 🎯 Try It

1. **Review** - Click "Details" to see full loan info
2. **Approve** - Click "Approve" button
3. **Add Notes** - Enter approval notes
4. **Confirm** - Portal shows in history
5. **Repeat** - Send more test loans!

## 🔗 Connect to n8n

In n8n workflow, add HTTP Request node:

**Method:** POST  
**URL:** `https://your-backend-url.com/api/webhook`  
**Body:** Same as curl test above (with your loan data)

When loan officer approves/denies → n8n gets callback → Workflow continues!

## 📊 Portal Features

**Header Stats** - Pending/Approved/Denied counts  
**Metrics** - Loan volume, pending amount  
**Loan Cards** - Quick view of all details  
**Detail Modal** - Full application review  
**Decision Modal** - Approve/Deny with conditions  
**History** - Timeline of all decisions

## 💼 For Loan Officers

1. Check pending loans in portal
2. Click application to see details
3. Review credit score, income, DTI
4. Check document verification status
5. See risk assessment
6. Click Approve or Deny
7. Add your name and notes
8. Submit decision
9. Decision sent back to n8n

## 🎨 Beautiful UI

- Navy blue professional theme
- Gold accents for highlighting
- Card-based responsive layout
- Real-time stats dashboard
- Smooth animations
- Mobile optimized

## 📱 Mobile Friendly

Works great on:
- Desktop (full featured)
- Tablet (responsive)
- Mobile (touch optimized)

## ⚙️ API Endpoints

```
POST   /api/webhook                      # n8n sends application
GET    /api/loans/pending                # Get pending loans
GET    /api/loans/<id>                   # Get loan details
POST   /api/loans/<id>/approve           # Approve loan
POST   /api/loans/<id>/deny              # Deny loan
GET    /api/loans/history                # Get approval history
GET    /api/stats                        # Get dashboard stats
```

## 💾 Data

Stored in JSON files:
- `pending_loans.json` - Applications waiting
- `loan_history.json` - All decisions

Delete them to reset.

## 🚢 Deploy

### Replit (Easiest)
1. Create Replit
2. Upload files
3. Click "Run"
4. Share URL with n8n

### Railway/Heroku
```bash
git push
# Follow deployment steps
```

## 🐛 Troubleshooting

**Nothing showing?**
- Make sure Flask is running
- Check http://localhost:5050
- Send test curl command

**Can't approve?**
- Check browser console (F12)
- Verify callback URL
- Check Flask logs

## ✅ Hackathon Checklist

- [ ] Run `pip install -r requirements.txt`
- [ ] Run `python app.py`
- [ ] Test with curl command above
- [ ] See application in portal
- [ ] Test approve/deny
- [ ] Deploy to Replit
- [ ] Connect n8n webhook
- [ ] Demo to judges
- [ ] Win! 🏆

## 📞 Quick Help

**Where's the portal?**
→ http://localhost:5050

**How to send loans?**
→ Use curl command above (or n8n webhook)

**How to approve?**
→ Click application, click Approve, enter name

**How to see decisions?**
→ Check History section on portal

## 🎯 Next Steps

1. `python app.py`
2. Send test curl command
3. Open http://localhost:5050
4. Click approve/deny
5. Check history
6. Deploy!

---

**Ready?**
```bash
python app.py
```

Visit: http://localhost:5050

Enjoy your professional loan approval portal! 🏦✨
