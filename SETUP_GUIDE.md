# University GPS Navigation System - Setup Guide

## What I've Created for You

### 1. **Backend (apps.py)**
- Fixed errors in your Flask app:
  - Changed `from flask_colors import CORS` to `from flask_cors import CORS`
  - Fixed `Flask(_name_)` to `Flask(__name__)`
  - Fixed dictionary syntax error in the response
- Added SQLAlchemy database with ClassRoom model
- Database stores: name, description, latitude, longitude, image_path, building, floor
- Created RESTful API endpoints:
  - `GET /api/classrooms` - Get all classrooms
  - `POST /api/classroom` - Add new classroom
  - `PUT /api/classroom/<id>` - Update classroom
  - `DELETE /api/classroom/<id>` - Delete classroom
  - `POST /api/nearby` - Find classrooms near user location

### 2. **Frontend (gps-navigation.html)**
- Interactive map using Leaflet.js
- GPS tracking - shows user's current location
- Displays all classrooms as markers on the map
- Sidebar with list of all classrooms
- Click on classroom to center map on it
- Find nearby classrooms based on GPS location

### 3. **Database (SQLite)**
- Automatically created when you run the app
- File: `university.db`

## Next Steps

### Step 1: Install Dependencies
```
pip install -r requirements.txt
```

### Step 2: Run the Flask Server
```
python apps.py
```
The server will run on `http://localhost:5000`

### Step 3: Add Classroom Data
You can add classrooms via API or Python shell:

**Option A: Using Python Shell**
```python
python
>>> from apps import app, db, ClassRoom
>>> with app.app_context():
...     classroom = ClassRoom(
...         name="Class A1",
...         description="Computer Science Lab",
...         latitude=3.8667,
...         longitude=11.5167,
...         building="Building A",
...         floor=1
...     )
...     db.session.add(classroom)
...     db.session.commit()
```

**Option B: Using cURL/API**
```bash
curl -X POST http://localhost:5000/api/classroom \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Class A1",
    "description": "Computer Science Lab",
    "latitude": 3.8667,
    "longitude": 11.5167,
    "building": "Building A",
    "floor": 1
  }'
```

### Step 4: Open GPS Navigation
Open `gps-navigation.html` in your browser to:
- View the interactive map
- Click "Get My Location" to see GPS coordinates
- See nearby classrooms
- Click on classroom names to navigate

## Image Storage (Classes)

For storing class images, you have two options:

### Option 1: Store Image Paths in Database
The `image_path` field stores relative paths like `images/classroom1.jpg`

### Option 2: Store Images as Blobs (Advanced)
Add this to ClassRoom model:
```python
image_data = db.Column(db.LargeBinary)
```

## GPS/Location Features Included

1. **User Location Tracking** - Get user's GPS coordinates
2. **Nearby Classroom Detection** - Find classrooms within specified radius
3. **Map Navigation** - Click on map to explore
4. **Distance Calculation** - Ready for implementation
5. **Route Planning** - Ready for enhancement

## To Make Pr. Victor Mbarika's Image First
When adding classrooms, order them by importance or add an `order` field to the model and sort by it.
