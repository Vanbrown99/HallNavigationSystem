from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import os
from datetime import datetime

app = Flask(__name__, static_folder='.')

# Enable CORS - Allow all origins for development
CORS(app, supports_credentials=True)
app.config['JSON_SORT_KEYS'] = False

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///university.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

# Database Models
class ClassRoom(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    image_path = db.Column(db.String(255))
    building = db.Column(db.String(100))
    floor = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'image_path': self.image_path,
            'building': self.building,
            'floor': self.floor
        }

# Test endpoint
@app.route('/api/test', methods=['GET'])
def test():
    return jsonify({'status': 'Server is running!', 'message': 'API is working correctly'})

# API Routes
@app.route('/api/classrooms', methods=['GET', 'OPTIONS'])
def get_classrooms():
    if request.method == 'OPTIONS':
        return '', 204
    try:
        classrooms = ClassRoom.query.all()
        return jsonify([classroom.to_dict() for classroom in classrooms])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/classroom/<int:id>', methods=['GET'])
def get_classroom(id):
    classroom = ClassRoom.query.get_or_404(id)
    return jsonify(classroom.to_dict())

@app.route('/api/classroom', methods=['POST'])
def add_classroom():
    data = request.json
    try:
        classroom = ClassRoom(
            name=data['name'],
            description=data.get('description'),
            latitude=data['latitude'],
            longitude=data['longitude'],
            image_path=data.get('image_path'),
            building=data.get('building'),
            floor=data.get('floor')
        )
        db.session.add(classroom)
        db.session.commit()
        return jsonify(classroom.to_dict()), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/classroom/<int:id>', methods=['PUT'])
def update_classroom(id):
    classroom = ClassRoom.query.get_or_404(id)
    data = request.json
    classroom.name = data.get('name', classroom.name)
    classroom.description = data.get('description', classroom.description)
    classroom.latitude = data.get('latitude', classroom.latitude)
    classroom.longitude = data.get('longitude', classroom.longitude)
    classroom.image_path = data.get('image_path', classroom.image_path)
    classroom.building = data.get('building', classroom.building)
    classroom.floor = data.get('floor', classroom.floor)
    db.session.commit()
    return jsonify(classroom.to_dict())

@app.route('/api/classroom/<int:id>', methods=['DELETE'])
def delete_classroom(id):
    classroom = ClassRoom.query.get_or_404(id)
    db.session.delete(classroom)
    db.session.commit()
    return jsonify({'message': 'Classroom deleted'}), 200

@app.route('/api/nearby', methods=['POST', 'OPTIONS'])
def get_nearby_classrooms():
    if request.method == 'OPTIONS':
        return '', 204
    
    data = request.json
    user_lat = data['latitude']
    user_lon = data['longitude']
    radius = data.get('radius', 0.01)  # Default 0.01 degrees (~1km)
    
    classrooms = ClassRoom.query.filter(
        ClassRoom.latitude.between(user_lat - radius, user_lat + radius),
        ClassRoom.longitude.between(user_lon - radius, user_lon + radius)
    ).all()
    
    return jsonify([classroom.to_dict() for classroom in classrooms])

# Serve HTML files
@app.route('/')
def index():
    return send_from_directory('.', 'home.html')

@app.route('/<path:filename>')
def serve_file(filename):
    if filename.endswith('.html') or filename.endswith('.css') or filename.endswith('.js'):
        return send_from_directory('.', filename)
    return {'error': 'File not found'}, 404

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
