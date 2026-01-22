# 🎓 ICT University Campus Navigator

A web-based GPS navigation and indoor guidance system for ICT University that helps students, visitors, and staff easily find classrooms, offices, and facilities across campus. Features **audiovisual accessibility** for blind and visually impaired visitors.

## 🌟 What Does It Do?

This project combines **visual door recognition**, **audio descriptions**, and **accessibility features** to help all people navigate the university campus. Instead of getting lost, you can:

- 🚪 View photos of doors/halls for visual confirmation
- 🔊 **Listen to audio descriptions** of each location (NEW - Accessibility Feature)
- ➕ Add new locations with floor numbers and photos
- 🔐 **Admin-only access** to prevent unauthorized entries
- ♿ **Fully accessible** for blind and visually impaired visitors

## 🏗️ How the Project Works

### **Three Main Pages:**

#### 1. **Home (home.html)**
- Welcome page with information about the university
- Navigation menu to access other pages

#### 2. **Hall of Fame (hall.html)**
- Displays photos and information about university leaders/administration
- Shows profiles of Vice-Chancellors with their tenure periods
- 2×2 grid layout showing important figures

#### 3. **Directions (directions.html)** ⭐ **Main Feature**
- Interactive classroom list showing all campus locations
- Add new classrooms/halls with admin authentication:
  - **Name** (e.g., "Mbarika Hall", "Computer Lab A")
  - **Floor** (Ground, 1st, 2nd, 3rd, etc.)
  - **Directions/Notes** (e.g., "Next to library, turn left")
  - **Door Photo** (upload image of the door for visual identification)
- **Audio descriptions** for blind visitors
- **Admin login** required to add/manage locations

## 🎵 AudioVisual Accessibility Features

### **For Blind and Visually Impaired Visitors:**

#### **Listen Button** 🔊
Each classroom has a **"Listen"** button that reads the location information aloud:
- Classroom name
- Floor location
- Direction/navigation notes

#### **How It Works:**
1. Find a hall in the list
2. Click the blue **"Listen"** button
3. Your browser will read the information using text-to-speech
4. Listen at a slightly slower pace (0.9x speed) for clarity
5. Click again to listen to different halls

#### **Browser Compatibility:**
- ✅ Chrome, Firefox, Safari, Edge (all modern browsers)
- ✅ Works on desktop and mobile
- ✅ Uses Web Speech API (built into browsers)

#### **Example Audio Output:**
> "The Mbarika Hall is located on the first floor. Next to the library, turn left at the main corridor."

### **Image Display**
- Large, high-resolution photos of each hall/door
- 300px height for clear visibility
- Helps with visual identification

## 💾 Database - Complete Specification

### **Database Technology:**
- **Type**: SQLite (embedded, file-based)
- **File**: `university.db` (auto-created)
- **ORM**: Flask-SQLAlchemy
- **Location**: Root project directory

### **Database Schema - ClassRoom Table:**

| Field | Type | Required | Purpose |
|-------|------|----------|---------|
| `id` | Integer | Yes | Unique identifier (Primary Key) |
| `name` | String(100) | Yes | Classroom/Hall name |
| `description` | Text | No | Directions and notes |
| `floor` | String(50) | Yes | Floor number/name |
| `latitude` | Float | Yes | GPS latitude coordinate |
| `longitude` | Float | Yes | GPS longitude coordinate |
| `image_path` | String(255) | No | Base64 encoded image data |
| `building` | String(100) | No | Building name (for reference) |
| `created_at` | DateTime | Auto | Timestamp when added |

### **Data Storage Details:**

#### **Image Storage:**
- Images uploaded are converted to **Base64 format**
- Stored directly in database (not as file path)
- Reduces file system dependencies
- All image data is embedded in the database
- Maximum image size: Browser limit (typically 5-10MB)

#### **GPS Coordinates:**
- **Latitude**: North-South position
- **Longitude**: East-West position
- **Default Campus Location**: 3.8650°N, 11.5050°E (ICT University Yaoundé)
- Precision: 4 decimal places (approx. 11 meters accuracy)

#### **Timestamps:**
- Automatically recorded when location is added
- Format: ISO 8601 (e.g., `2026-01-13 14:30:45`)
- Used for tracking data modifications

### **Database Queries (How Data Is Used):**

#### **Adding a Location:**
```python
INSERT INTO classroom (name, floor, description, latitude, longitude, image_path, created_at)
VALUES ('Mbarika Hall', 'First Floor', 'Next to library', 3.8650, 11.5050, 'base64...', NOW())
```

#### **Retrieving All Locations:**
```python
SELECT * FROM classroom ORDER BY created_at DESC
```

#### **Updating a Location:**
```python
UPDATE classroom 
SET description = 'New directions'
WHERE id = 1
```

#### **Deleting a Location:**
```python
DELETE FROM classroom WHERE id = 1
```

### **Sample Database Records:**

When you first run the app, 6 sample locations are added:

| ID | Name | Floor | Description |
|----|------|-------|-------------|
| 1 | Pr. Victor Mbarika's Office | First Floor | Administration block, next to main office |
| 2 | Computer Science Lab A | Ground Floor | Turn left at main corridor |
| 3 | Physics Laboratory | Second Floor | Science building, well-lit area |
| 4 | Mathematics Classroom 101 | First Floor | Near staircase A |
| 5 | Engineering Workshop | Ground Floor | Industrial zone, large open space |
| 6 | Library - Main Hall | First Floor | Central building, air-conditioned |

## 🔐 Admin Authentication System

### **Login Credentials:**
The application requires admin login to add/modify locations:

| Username | Password |
|----------|----------|
| `freddy` | `freddy123` |
| `brown` | `brown456` |

### **How Admin Login Works:**

1. Click on **"Admin Login"** header to expand
2. Enter name and password
3. Click **"Login"** button
4. If correct: Add Classroom form appears
5. If incorrect: Error message displayed

### **Admin Features:**
- ✅ Add new classroom locations
- ✅ Upload door/hall photos
- ✅ Modify location details
- ✅ Delete incorrect entries
- ✅ Access restricted from regular visitors

### **Security Notes:**
- Credentials stored in JavaScript (development only)
- For production: Use proper authentication server
- Visitors can only view, search, and listen

## 🛠️ Technology Stack

### **Frontend (What you see):**
- **HTML/CSS/JavaScript** - Web interface
- **Font Awesome** - Icons and symbols
- **Roboto Font** - Clean, modern typography
- **Web Speech API** - Audio narration for accessibility

### **Backend (The engine):**
- **Flask** (v3.0.0) - Python web server
- **SQLite** - Database with automatic initialization
- **Flask-CORS** (v4.0.0) - Cross-origin requests
- **Flask-SQLAlchemy** (v3.1.1) - ORM for database management
- **Flask-Migrate** (v4.0.5) - Database migrations

### **Browser Features Used:**
- **File API** - Image upload and Base64 conversion
- **Web Speech API** - Text-to-speech for audio descriptions

## 📋 Project Structure

```
SEN 2/
├── home.html              # Home page
├── about.html             # About page
├── hall.html              # Hall of Fame page
├── directions.html        # Main Navigation page ⭐
├── gps-navigation.html    # Alternative GPS view
├── apps.py                # Backend Flask server
├── add_sample_data.py     # Script to add sample classrooms
├── design.js              # Shared JavaScript functions
├── requirements.txt       # Python dependencies
├── university.db          # SQLite Database (auto-created)
└── images/
    └── style.css          # Shared styles
```

## 🚀 How to Run the Project

### **Step 1: Install Python Dependencies**
```
pip install -r requirements.txt
```

### **Step 2: Start the Server**
```
python apps.py
```
The server will run on: `http://127.0.0.1:5000`

### **Step 3: Open in Browser**
Visit: `http://127.0.0.1:5000/directions.html`

## 📖 Using the Application

### **To Browse Classrooms (Visitor):**

1. Open the website
2. Scroll through the **"All Classrooms"** list
3. View photos of each location
4. Click the blue **"Listen"** button to hear description
5. Search by name using the search bar

### **To Add a New Classroom (Admin):**

1. Click **"Admin Login"** to expand login form
2. Enter credentials:
   - Name: `freddy` or `brown`
   - Password: corresponding password
3. Click **"Login"**
4. Enter classroom details:
   - **Classroom Name**: Required (e.g., "Mbarika Hall")
   - **Floor**: Required (select from dropdown)
   - **Directions/Notes**: Optional (e.g., "Turn left at main corridor")
   - **Upload Photo**: Optional (click to add door/hall image)
5. Click **"Add Location"**
6. New location appears immediately in the list

### **To Find a Classroom (Any User):**

1. Use the search bar to filter by name
2. View the full-size photo
3. Read the directions
4. Click **"Listen"** to hear audio description

### **To Delete a Classroom (Admin Only):**

1. Login as admin
2. Find the classroom in the list
3. Click the red **"Delete"** button
4. Location is removed from database

## 🎨 Customization

### **Change Admin Credentials:**
Edit `directions.html`, find this section:
```javascript
const ADMIN_CREDENTIALS = {
    'freddy': 'freddy123',
    'brown': 'brown456'
};
```

### **Change Colors:**
Edit `images/style.css`:
- Primary color: `#667eea` (purple)
- Audio button: `#6c63ff` (blue-purple)
- Delete button: `#dc3545` (red)

### **Change University Location:**
Edit `directions.html`, find:
```javascript
const defaultLat = 3.8650;  // Latitude for ICT University Yaoundé
const defaultLon = 11.5050; // Longitude for ICT University Yaoundé
```

### **Change University Name:**
Update `<title>` tags in HTML files

## 🚀 Future Enhancements

Possible features to add:
- 🔍 Advanced search with filters
- 🛣️ Route calculation between buildings
- ⏰ Room scheduling/availability
- 💬 User ratings/reviews
- 📸 Multiple photos per classroom
- 🔔 Notifications and alerts
- 👥 User accounts and bookmarks
- 🌍 Multiple language support for audio
- 📱 Mobile app version
- 🔊 Adjustable speech speed and volume

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| Server won't start | Make sure Python is installed and port 5000 is available |
| Login fails | Check credentials (freddy/freddy123 or brown/brown456) |
| Audio not working | Enable speakers, check browser permission, reload page |
| Images not showing | Clear browser cache, re-upload image, check file size |
| Database error | Delete `university.db` and restart server |
| CORS errors | Server must be running on http://127.0.0.1:5000 |

## 📞 Support

For issues or questions:
1. Check the troubleshooting section above
2. Verify all files are in the correct directory
3. Ensure Python dependencies are installed: `pip install -r requirements.txt`
4. Check browser console for errors (Press F12)
5. Verify server is running: `python apps.py`

## 📄 License

This project is created for ICT University. Feel free to modify and use as needed.

---

**Made with ❤️ for ICT University - Accessible to All**

**Key Features:**
- ♿ Fully accessible for blind and visually impaired visitors
- 🔐 Admin-protected location management
- 🎵 Audio descriptions for all locations
- 📸 High-quality photo display
- 🗄️ SQLite database with robust data storage

Last Updated: January 13, 2026
