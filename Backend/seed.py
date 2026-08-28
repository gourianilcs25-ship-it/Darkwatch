from app import create_app, db
from models import User, Threat, Leak, IOC, Alert
from datetime import datetime

app = create_app()

with app.app_context():
    db.create_all()
    if not User.query.filter_by(username='admin').first():
        u = User(username='admin', email='admin@example.com', role='admin')
        u.set_password('adminpass')
        db.session.add(u)
    # sample threats
    if Threat.query.count() == 0:
        t1 = Threat(title='Leaked credentials dump on forum', category='Credentials', severity='High', source='Forum A')
        t2 = Threat(title='Malicious domain discovered', category='Domain', severity='Medium', source='Crawler')
        db.session.add_all([t1, t2])
    # sample leak
    if Leak.query.count() == 0:
        l = Leak(email='user@example.com', password_hash='hashedpw', breach_source='BreachDB', breach_date=datetime.utcnow())
        db.session.add(l)
    # sample ioc
    if IOC.query.count() == 0:
        i = IOC(type='IP', value='192.0.2.1', severity='High', description='Known malicious IP')
        db.session.add(i)
    db.session.commit()
    print('Seeded database')
