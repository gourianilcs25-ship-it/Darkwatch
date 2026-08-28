from flask import Blueprint, request, jsonify, send_file
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from extensions import db
from models import User, Threat, Leak, IOC, Alert
from datetime import datetime
from functools import wraps

bp = Blueprint('api', __name__)


def admin_required(fn):
    @wraps(fn)
    @jwt_required()
    def wrapper(*args, **kwargs):
        ident = get_jwt_identity()
        user = User.query.get(ident.get('id'))
        if not user or not user.is_admin():
            return jsonify({'msg': 'admin_required'}), 403
        return fn(*args, **kwargs)
    return wrapper


# --- Auth ---
@bp.route('/auth/register', methods=['POST'])
def register():
    data = request.get_json() or {}
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    if not username or not email or not password:
        return jsonify({'msg': 'Missing fields'}), 400
    if User.query.filter((User.username == username) | (User.email == email)).first():
        return jsonify({'msg': 'User exists'}), 400
    user = User(username=username, email=email)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    return jsonify({'msg': 'User created'}), 201


@bp.route('/auth/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        return jsonify({'msg': 'Missing fields'}), 400
    user = User.query.filter((User.username == username) | (User.email == username)).first()
    if user and user.check_password(password):
        token = create_access_token(identity={'id': user.id, 'username': user.username})
        return jsonify({'access_token': token}), 200
    return jsonify({'msg': 'Bad credentials'}), 401


# --- Threats ---
@bp.route('/threats', methods=['GET'])
@jwt_required()
def list_threats():
    args = request.args
    limit = int(args.get('limit', 50))
    q = Threat.query.order_by(Threat.timestamp.desc()).limit(limit).all()
    return jsonify([{
        'id': t.id,
        'title': t.title,
        'category': t.category,
        'severity': t.severity,
        'source': t.source,
        'timestamp': t.timestamp.isoformat()
    } for t in q])


@bp.route('/threats/search', methods=['GET'])
@jwt_required()
def search_threats():
    q = request.args.get('q','')
    page = int(request.args.get('page',1))
    per = int(request.args.get('per',20))
    base = Threat.query.filter((Threat.title.ilike(f'%{q}%')) | (Threat.category.ilike(f'%{q}%')))
    total = base.count()
    items = base.order_by(Threat.timestamp.desc()).offset((page-1)*per).limit(per).all()
    return jsonify({'total': total, 'page': page, 'per': per, 'items':[{'id':t.id,'title':t.title,'category':t.category,'severity':t.severity,'timestamp':t.timestamp.isoformat()} for t in items]})


@bp.route('/threats', methods=['POST'])
@jwt_required()
def create_threat():
    data = request.get_json() or {}
    t = Threat(
        title=data.get('title'),
        category=data.get('category'),
        severity=data.get('severity'),
        source=data.get('source'),
        timestamp=datetime.fromisoformat(data.get('timestamp')) if data.get('timestamp') else datetime.utcnow()
    )
    db.session.add(t)
    db.session.commit()
    return jsonify({'msg': 'Threat created', 'id': t.id}), 201


# --- Leaks ---
@bp.route('/leaks/search', methods=['GET'])
@jwt_required()
def search_leaks():
    email = request.args.get('email')
    # If email is provided, perform a filtered search. Otherwise return
    # the most recent leaks so the UI can show data without requiring input.
    if email:
        results = Leak.query.filter(Leak.email.ilike(f"%{email}%")).all()
    else:
        results = Leak.query.order_by(Leak.breach_date.desc()).limit(50).all()
    return jsonify([{
        'id': l.id,
        'email': l.email,
        'breach_source': l.breach_source,
        'breach_date': l.breach_date.isoformat() if l.breach_date else None
    } for l in results])


# --- IOCs ---
@bp.route('/iocs', methods=['GET'])
@jwt_required()
def list_iocs():
    q = IOC.query.all()
    return jsonify([{'id': i.id, 'type': i.type, 'value': i.value, 'severity': i.severity, 'description': i.description} for i in q])


@bp.route('/iocs', methods=['POST'])
@jwt_required()
def create_ioc():
    data = request.get_json() or {}
    i = IOC(type=data.get('type'), value=data.get('value'), severity=data.get('severity'), description=data.get('description'))
    db.session.add(i)
    db.session.commit()
    return jsonify({'msg': 'IOC created', 'id': i.id}), 201


# --- Alerts ---
@bp.route('/alerts', methods=['GET'])
@jwt_required()
def list_alerts():
    q = Alert.query.order_by(Alert.created_at.desc()).limit(100).all()
    return jsonify([{'id': a.id, 'title': a.title, 'severity': a.severity, 'created_at': a.created_at.isoformat()} for a in q])


# --- Analytics ---
@bp.route('/analytics/summary', methods=['GET'])
@jwt_required()
def analytics_summary():
    total_threats = Threat.query.count()
    high_sev = Threat.query.filter_by(severity='Critical').count()
    leaked_count = Leak.query.count()
    ioc_count = IOC.query.count()
    return jsonify({'total_threats': total_threats, 'high_severity_alerts': high_sev, 'leaked_credentials': leaked_count, 'ioc_count': ioc_count})


# --- Reports (PDF) ---
@bp.route('/reports/summary', methods=['GET'])
@jwt_required()
def generate_report():
    # Lazy-import heavy PDF libs to avoid loading them on every startup
    import io
    from reportlab.lib.pagesizes import letter
    from reportlab.pdfgen import canvas

    # Create a simple PDF summary of counts
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    p.setFont('Helvetica-Bold', 16)
    p.drawString(72, 720, 'DarkWatch - Threat Summary Report')

    # simple metrics
    total_threats = Threat.query.count()
    high_sev = Threat.query.filter_by(severity='Critical').count()
    leaked_count = Leak.query.count()
    ioc_count = IOC.query.count()

    p.setFont('Helvetica', 12)
    y = 680
    p.drawString(72, y, f'Total Threats Detected: {total_threats}')
    y -= 20
    p.drawString(72, y, f'High Severity Alerts: {high_sev}')
    y -= 20
    p.drawString(72, y, f'Leaked Credentials Count: {leaked_count}')
    y -= 20
    p.drawString(72, y, f'IOC Count: {ioc_count}')

    p.showPage()
    p.save()
    buffer.seek(0)

    return send_file(buffer, mimetype='application/pdf', download_name='darkwatch_summary.pdf')


# --- Admin utilities: bulk upload CSV ---
@bp.route('/admin/upload/<dataset>', methods=['POST'])
@jwt_required()
def admin_upload(dataset):
    # expects a multipart form with file
    if 'file' not in request.files:
        return jsonify({'msg': 'file missing'}), 400
    f = request.files['file']
    # Validate filename extension
    filename = getattr(f, 'filename', '') or ''
    if not filename.lower().endswith('.csv'):
        return jsonify({'msg': 'file must be a CSV'}), 400
    # Lazy-import pandas to avoid import cost during startup
    import pandas as pd
    # Try reading CSV, handle encoding issues gracefully and return a 400
    try:
        df = pd.read_csv(f)
    except UnicodeDecodeError:
        try:
            f.stream.seek(0)
        except Exception:
            try:
                f.seek(0)
            except Exception:
                pass
        try:
            df = pd.read_csv(f, encoding='latin1')
        except Exception:
            return jsonify({'msg': 'invalid CSV or unsupported encoding'}), 400
    except Exception:
        return jsonify({'msg': 'invalid CSV'}), 400
    created = 0
    if dataset == 'leaks':
        for _, row in df.iterrows():
            leak = Leak(email=row.get('email'), password_hash=row.get('password_hash'), breach_source=row.get('breach_source'))
            db.session.add(leak)
            created += 1
    elif dataset == 'iocs':
        for _, row in df.iterrows():
            i = IOC(type=row.get('type'), value=row.get('value'), severity=row.get('severity'), description=row.get('description'))
            db.session.add(i)
            created += 1
    elif dataset == 'threats':
        for _, row in df.iterrows():
            t = Threat(title=row.get('title'), category=row.get('category'), severity=row.get('severity'), source=row.get('source'))
            db.session.add(t)
            created += 1
    else:
        return jsonify({'msg': 'unknown dataset'}), 400
    db.session.commit()
    return jsonify({'msg': 'uploaded', 'created': created})


# --- Admin user management ---
@bp.route('/admin/users', methods=['GET'])
@admin_required
def admin_list_users():
    users = User.query.all()
    return jsonify([{'id':u.id,'username':u.username,'email':u.email,'role':u.role} for u in users])


@bp.route('/admin/users', methods=['POST'])
@admin_required
def admin_create_user():
    data = request.get_json() or {}
    if not data.get('username') or not data.get('email') or not data.get('password'):
        return jsonify({'msg':'missing'}),400
    if User.query.filter((User.username==data.get('username'))|(User.email==data.get('email'))).first():
        return jsonify({'msg':'exists'}),400
    u = User(username=data.get('username'), email=data.get('email'), role=data.get('role','analyst'))
    u.set_password(data.get('password'))
    db.session.add(u)
    db.session.commit()
    return jsonify({'msg':'created','id':u.id}),201


@bp.route('/admin/users/<int:user_id>', methods=['DELETE'])
@admin_required
def admin_delete_user(user_id):
    u = User.query.get_or_404(user_id)
    db.session.delete(u)
    db.session.commit()
    return jsonify({'msg':'deleted'})


# --- CSV export endpoints ---
@bp.route('/reports/export_csv/<dataset>', methods=['GET'])
@jwt_required()
def export_csv(dataset):
    import csv
    from io import StringIO
    si = StringIO()
    writer = csv.writer(si)
    if dataset == 'threats':
        writer.writerow(['id','title','category','severity','source','timestamp'])
        for t in Threat.query.all():
            writer.writerow([t.id,t.title,t.category,t.severity,t.source,t.timestamp.isoformat()])
    elif dataset == 'leaks':
        writer.writerow(['id','email','breach_source','breach_date'])
        for l in Leak.query.all():
            writer.writerow([l.id,l.email,l.breach_source,(l.breach_date.isoformat() if l.breach_date else '')])
    elif dataset == 'iocs':
        writer.writerow(['id','type','value','severity','description'])
        for i in IOC.query.all():
            writer.writerow([i.id,i.type,i.value,i.severity,i.description])
    else:
        return jsonify({'msg':'unknown'}),400
    si.seek(0)
    return send_file(io.BytesIO(si.getvalue().encode('utf-8')), mimetype='text/csv', download_name=f'{dataset}.csv')


# --- AI analysis stub ---
@bp.route('/ai/analyze', methods=['POST'])
@jwt_required()
def ai_analyze():
    # Accept file upload or JSON payload and return a dummy classification and risk score
    payload = request.form.get('text') or ''
    # In production this would call a model; here we return a stubbed response
    return jsonify({'classification':'suspicious','risk_score':0.73,'notes':'This is a simulated AI result.'})
