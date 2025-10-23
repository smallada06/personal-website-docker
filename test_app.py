"""
Test suite for the Flask personal website application
"""
import pytest
import sys
import os

# Add the parent directory to the path so we can import our modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app
from DAL import ProjectDAL
import tempfile
import sqlite3


class TestFlaskApp:
    """Test cases for the Flask application routes and functionality"""
    
    @pytest.fixture
    def client(self):
        """Create a test client for the Flask app"""
        app.config['TESTING'] = True
        app.config['SECRET_KEY'] = 'test-secret-key'
        with app.test_client() as client:
            yield client
    
    def test_index_route(self, client):
        """Test the home page loads correctly"""
        response = client.get('/')
        assert response.status_code == 200
        assert b'html' in response.data.lower()
    
    def test_about_route(self, client):
        """Test the about page loads correctly"""
        response = client.get('/about')
        assert response.status_code == 200
        assert b'html' in response.data.lower()
    
    def test_resume_route(self, client):
        """Test the resume page loads correctly"""
        response = client.get('/resume')
        assert response.status_code == 200
        assert b'html' in response.data.lower()
    
    def test_projects_route(self, client):
        """Test the projects page loads correctly"""
        response = client.get('/projects')
        assert response.status_code == 200
        assert b'html' in response.data.lower()
    
    def test_contact_route_get(self, client):
        """Test the contact page loads correctly with GET request"""
        response = client.get('/contact')
        assert response.status_code == 200
        assert b'html' in response.data.lower()
    
    def test_contact_route_post(self, client):
        """Test the contact form submission"""
        response = client.post('/contact', data={
            'name': 'Test User',
            'email': 'test@example.com',
            'subject': 'Test Subject',
            'message': 'Test message content'
        })
        # Should redirect to thank you page
        assert response.status_code == 302 or response.status_code == 200
    
    def test_add_project_route_get(self, client):
        """Test the add project page loads correctly"""
        response = client.get('/add_project')
        assert response.status_code == 200
        assert b'html' in response.data.lower()
    
    def test_thankyou_route(self, client):
        """Test the thank you page loads correctly"""
        response = client.get('/thankyou')
        assert response.status_code == 200
        assert b'html' in response.data.lower()
    
    def test_allowed_file_function(self):
        """Test the allowed_file function works correctly"""
        from app import allowed_file
        
        # Test allowed extensions
        assert allowed_file('image.png') == True
        assert allowed_file('photo.jpg') == True
        assert allowed_file('picture.jpeg') == True
        assert allowed_file('animation.gif') == True
        assert allowed_file('image.webp') == True
        
        # Test disallowed extensions
        assert allowed_file('document.pdf') == False
        assert allowed_file('script.py') == False
        assert allowed_file('noextension') == False
        assert allowed_file('image.bmp') == False
