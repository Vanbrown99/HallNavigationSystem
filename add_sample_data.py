#!/usr/bin/env python
"""
Script to add sample classroom data to the database
Run this once to populate the database with test data
"""

from apps import app, db, ClassRoom

def add_sample_classrooms():
    """Add sample classroom data"""
    with app.app_context():
        # Check if data already exists
        if ClassRoom.query.first():
            print("Data already exists in the database!")
            return
        
        classrooms = [
            
        ]
        
        for classroom_data in classrooms:
            classroom = ClassRoom(**classroom_data)
            db.session.add(classroom)
            print(f"Added: {classroom_data['name']}")
        
        db.session.commit()
        print(f"\nSuccessfully added {len(classrooms)} classrooms to the database!")

if __name__ == '__main__':
    add_sample_classrooms()
