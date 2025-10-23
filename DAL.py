import sqlite3
import os

class ProjectDAL:
    def __init__(self, db_path='projects.db'):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize the database and create the projects table if it doesn't exist"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                image_filename TEXT,
                tech_stack TEXT,
                github_link TEXT,
                created_date DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def get_connection(self):
        """Get a database connection"""
        return sqlite3.connect(self.db_path)
    
    def add_project(self, title, description, image_filename=None, tech_stack=None, github_link=None):
        """Add a new project to the database"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO projects (title, description, image_filename, tech_stack, github_link)
            VALUES (?, ?, ?, ?, ?)
        ''', (title, description, image_filename, tech_stack, github_link))
        
        project_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return project_id
    
    def get_all_projects(self):
        """Get all projects from the database"""
        conn = self.get_connection()
        conn.row_factory = sqlite3.Row  # This allows us to access columns by name
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM projects ORDER BY created_date DESC')
        projects = cursor.fetchall()
        
        conn.close()
        return projects
    
    def get_project_by_id(self, project_id):
        """Get a specific project by ID"""
        conn = self.get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM projects WHERE id = ?', (project_id,))
        project = cursor.fetchone()
        
        conn.close()
        return project
    
    def update_project(self, project_id, title, description, image_filename=None, tech_stack=None, github_link=None):
        """Update an existing project"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE projects 
            SET title = ?, description = ?, image_filename = ?, tech_stack = ?, github_link = ?
            WHERE id = ?
        ''', (title, description, image_filename, tech_stack, github_link, project_id))
        
        conn.commit()
        conn.close()
        return cursor.rowcount > 0
    
    def delete_project(self, project_id):
        """Delete a project from the database"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM projects WHERE id = ?', (project_id,))
        
        conn.commit()
        conn.close()
        return cursor.rowcount > 0
