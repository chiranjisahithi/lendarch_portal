"""
🏦 LENDARCH - Loan Approval Portal
Professional loan approval management system for n8n workflows
"""

from flask import Flask, request, jsonify, render_template
import json
import os
from datetime import datetime
from pathlib import Path
import requests

app = Flask(__name__)

# Configuration
APPROVALS_FILE = "pending_loans.json"
APPROVED_FILE = "loan_history.json"

def init_files():
    """Initialize JSON files if they don't exist"""
    if not os.path.exists(APPROVALS_FILE):
        with open(APPROVALS_FILE, 'w') as f:
            json.dump([], f)
    
    if not os.path.exists(APPROVED_FILE):
        with open(APPROVED_FILE, 'w') as f:
            json.dump([], f)


def load_loans():
    """Load all pending loans"""
    try:
        with open(APPROVALS_FILE, 'r') as f:
            return json.load(f)
    except:
        return []


def save_loans(loans):
    """Save loans to file"""
    with open(APPROVALS_FILE, 'w') as f:
        json.dump(loans, f, indent=2)


def load_history():
    """Load loan history"""
    try:
        with open(APPROVED_FILE, 'r') as f:
            return json.load(f)
    except:
        return []


def save_history(history):
    """Save loan history"""
    with open(APPROVED_FILE, 'w') as f:
        json.dump(history, f, indent=2)


# ============================================================================
# ROUTES
# ============================================================================

@app.route('/')
def index():
    """Serve the Lendarch portal"""
    return render_template('index.html')


@app.route('/api/webhook', methods=['POST'])
def receive_from_n8n():
    """
    Receive loan application from n8n workflow
    
    Expected JSON:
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
        "callback_url": "https://n8n.com/webhook/resume/..."
    }
    """
    try:
        data = request.json
        
        # Validate required fields
        if not all(k in data for k in ['id', 'applicant', 'loan', 'callback_url']):
            return jsonify({'error': 'Missing required fields'}), 400
        
        loan = {
            'id': data.get('id'),
            'timestamp': datetime.now().isoformat(),
            'applicant': data.get('applicant'),
            'loan': data.get('loan'),
            'financial': data.get('financial', {}),
            'verification': data.get('verification', {}),
            'risk': data.get('risk', {}),
            'callback_url': data.get('callback_url'),
            'status': 'pending',
            'approved_by': None,
            'decision_time': None,
            'decision': None,
            'conditions': [],
            'notes': None
        }
        
        # Save to pending loans
        loans = load_loans()
        loans.append(loan)
        save_loans(loans)
        
        print(f"✅ Received loan application: {loan['id']} - {loan['applicant']['name']}")
        
        return jsonify({
            'status': 'received',
            'loan_id': loan['id'],
            'message': 'Loan application received and waiting for review'
        }), 200
    
    except Exception as e:
        print(f"❌ Error receiving from n8n: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/loans/pending', methods=['GET'])
def get_pending_loans():
    """Get all pending loan applications"""
    try:
        loans = load_loans()
        return jsonify(loans)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/loans/history', methods=['GET'])
def get_loan_history():
    """Get loan approval history"""
    try:
        history = load_history()
        return jsonify(history)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/loans/<loan_id>', methods=['GET'])
def get_loan_detail(loan_id):
    """Get details of a specific loan"""
    try:
        loans = load_loans()
        for loan in loans:
            if loan['id'] == loan_id:
                return jsonify(loan)
        
        return jsonify({'error': 'Loan not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/loans/<loan_id>/approve', methods=['POST'])
def approve_loan(loan_id):
    """
    Approve a loan application
    
    Expected JSON:
    {
        "approved_by": "Jane Manager",
        "notes": "Good credit profile",
        "conditions": ["Employment letter required"]
    }
    """
    try:
        data = request.json or {}
        approved_by = data.get('approved_by', 'Manager')
        notes = data.get('notes', '')
        conditions = data.get('conditions', [])
        
        loans = load_loans()
        loan_item = None
        
        # Find and update the loan
        for loan in loans:
            if loan['id'] == loan_id:
                loan['status'] = 'approved'
                loan['decision'] = 'approved'
                loan['approved_by'] = approved_by
                loan['decision_time'] = datetime.now().isoformat()
                loan['notes'] = notes
                loan['conditions'] = conditions
                loan_item = loan
                break
        
        if not loan_item:
            return jsonify({'error': 'Loan not found'}), 404
        
        # Save updated loans (move from pending)
        save_loans([l for l in loans if l['id'] != loan_id])
        
        # Add to history
        history = load_history()
        history.append(loan_item)
        save_history(history)
        
        # Call n8n callback
        try:
            response = requests.post(
                loan_item['callback_url'],
                json={
                    'decision': 'approved',
                    'loan_id': loan_id,
                    'approved_by': approved_by,
                    'notes': notes,
                    'conditions': conditions,
                    'timestamp': datetime.now().isoformat()
                },
                timeout=10
            )
            print(f"✅ Called n8n callback for approval {loan_id}: {response.status_code}")
        except Exception as e:
            print(f"⚠️ Could not call n8n callback: {e}")
        
        return jsonify({
            'status': 'approved',
            'loan_id': loan_id,
            'message': f'Loan approved by {approved_by}'
        }), 200
    
    except Exception as e:
        print(f"❌ Error approving: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/loans/<loan_id>/deny', methods=['POST'])
def deny_loan(loan_id):
    """
    Deny a loan application
    
    Expected JSON:
    {
        "denied_by": "Bob Supervisor",
        "reason": "Debt-to-income ratio too high"
    }
    """
    try:
        data = request.json or {}
        denied_by = data.get('denied_by', 'Manager')
        reason = data.get('reason', 'No reason provided')
        
        loans = load_loans()
        loan_item = None
        
        # Find and update the loan
        for loan in loans:
            if loan['id'] == loan_id:
                loan['status'] = 'denied'
                loan['decision'] = 'denied'
                loan['approved_by'] = denied_by
                loan['decision_time'] = datetime.now().isoformat()
                loan['notes'] = reason
                loan_item = loan
                break
        
        if not loan_item:
            return jsonify({'error': 'Loan not found'}), 404
        
        # Save updated loans (move from pending)
        save_loans([l for l in loans if l['id'] != loan_id])
        
        # Add to history
        history = load_history()
        history.append(loan_item)
        save_history(history)
        
        # Call n8n callback
        try:
            response = requests.post(
                loan_item['callback_url'],
                json={
                    'decision': 'denied',
                    'loan_id': loan_id,
                    'denied_by': denied_by,
                    'reason': reason,
                    'timestamp': datetime.now().isoformat()
                },
                timeout=10
            )
            print(f"✅ Called n8n callback for denial {loan_id}: {response.status_code}")
        except Exception as e:
            print(f"⚠️ Could not call n8n callback: {e}")
        
        return jsonify({
            'status': 'denied',
            'loan_id': loan_id,
            'message': f'Loan denied by {denied_by}'
        }), 200
    
    except Exception as e:
        print(f"❌ Error denying: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get dashboard statistics"""
    try:
        loans = load_loans()
        history = load_history()
        
        approved_count = len([h for h in history if h['decision'] == 'approved'])
        denied_count = len([h for h in history if h['decision'] == 'denied'])
        
        total_approved_amount = sum([h['loan']['amount'] for h in history if h['decision'] == 'approved'])
        pending_amount = sum([l['loan']['amount'] for l in loans])
        
        return jsonify({
            'pending': len(loans),
            'approved': approved_count,
            'denied': denied_count,
            'total': len(loans) + len(history),
            'total_approved_amount': total_approved_amount,
            'pending_amount': pending_amount
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'Lendarch Portal'})


# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    init_files()
    print("=" * 60)
    print("🏦 LENDARCH - Loan Approval Portal")
    print("=" * 60)
    print("📋 Portal: http://localhost:5050")
    print("📡 Webhook: POST http://localhost:5050/api/webhook")
    print("💾 Database: pending_loans.json, loan_history.json")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5050)
