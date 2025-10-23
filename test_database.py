"""
Test suite for the database functionality (DAL - Data Access Layer)
"""
import sys
import os
import tempfile
import sqlite3

# Add the parent directory to the path so we can import our modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from DAL import ProjectDAL


class TestProjectDAL:
    """Test cases for the ProjectDAL class and database operations"""
    
    def setup_method(self):
        """Set up a temporary database for each test"""
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.temp_db.close()
        self.dal = ProjectDAL(self.temp_db.name)
    
    def teardown_method(self):
        """Clean up the temporary database after each test"""
        try:
            os.unlink(self.temp_db.name)
        except:
            pass
    
    def test_database_initialization(self):
        """Test that the database and table are created correctly"""
        assert os.path.exists(self.temp_db.name)
        
        conn = sqlite3.connect(self.temp_db.name)
        cursor = conn.cursor()
        
        # Check if the projects table exists
        cursor.execute("""
            SELECT name FROM sqlite_master 
            WHERE type='table' AND name='projects'
        """)
        table_exists = cursor.fetchone()
        assert table_exists is not None
        
        conn.close()
    
    def test_add_project(self):
        """Test adding a new project to the database"""
        project_id = self.dal.add_project(
            title="Test Project",
            description="This is a test project",
            tech_stack="Python, Flask",
            github_link="https://github.com/test/project"
        )
        
        assert project_id is not None
        assert isinstance(project_id, int)
        assert project_id > 0
    
    def test_get_all_projects(self):
        """Test retrieving all projects from the database"""
        # Initially should be empty
        projects = self.dal.get_all_projects()
        assert len(projects) == 0
        
        # Add a project
        self.dal.add_project(
            title="Test Project 1",
            description="First test project"
        )
        
        # Should now have one project
        projects = self.dal.get_all_projects()
        assert len(projects) == 1
        assert projects[0]['title'] == "Test Project 1"
    
    def test_get_project_by_id(self):
        """Test retrieving a specific project by ID"""
        # Add a project
        project_id = self.dal.add_project(
            title="Specific Project",
            description="Project for ID testing",
            tech_stack="Python",
            github_link="https://github.com/test"
        )
        
        # Retrieve the project
        project = self.dal.get_project_by_id(project_id)
        assert project is not None
        assert project['title'] == "Specific Project"
        assert project['tech_stack'] == "Python"
        assert project['github_link'] == "https://github.com/test"
    
    def test_update_project(self):
        """Test updating an existing project"""
        # Add a project
        project_id = self.dal.add_project(
            title="Original Title",
            description="Original description"
        )
        
        # Update the project
        success = self.dal.update_project(
            project_id=project_id,
            title="Updated Title",
            description="Updated description",
            tech_stack="Python, Flask, SQLite"
        )
        
        assert success == True
        
        # Verify the update
        updated_project = self.dal.get_project_by_id(project_id)
        assert updated_project['title'] == "Updated Title"
        assert updated_project['description'] == "Updated description"
        assert updated_project['tech_stack'] == "Python, Flask, SQLite"
    
    def test_delete_project(self):
        """Test deleting a project from the database"""
        # Add a project
        project_id = self.dal.add_project(
            title="Project to Delete",
            description="This project will be deleted"
        )
        
        # Verify it exists
        project = self.dal.get_project_by_id(project_id)
        assert project is not None
        
        # Delete the project
        success = self.dal.delete_project(project_id)
        assert success == True
        
        # Verify it's gone
        deleted_project = self.dal.get_project_by_id(project_id)
        assert deleted_project is None
    
    def test_database_connection(self):
        """Test that database connections work properly"""
        conn = self.dal.get_connection()
        assert conn is not None
        
        # Test a simple query
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        assert result[0] == 1
        
        conn.close()
    
    def test_multiple_projects(self):
        """Test adding and managing multiple projects"""
        # Add multiple projects
        project1_id = self.dal.add_project("Project 1", "Description 1")
        project2_id = self.dal.add_project("Project 2", "Description 2")
        project3_id = self.dal.add_project("Project 3", "Description 3")
        
        # Get all projects
        projects = self.dal.get_all_projects()
        assert len(projects) == 3
        
        # Projects should be ordered by creation date (newest first)
        titles = [p['title'] for p in projects]
        assert "Project 3" in titles
        assert "Project 2" in titles
        assert "Project 1" in titles
