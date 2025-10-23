from flask import Flask, render_template, request, redirect, url_for, flash
import os
import uuid
from werkzeug.utils import secure_filename
from DAL import ProjectDAL

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this to a secure secret key

# Configure upload settings
UPLOAD_FOLDER = 'static/images'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Initialize the Data Access Layer
project_dal = ProjectDAL()

def allowed_file(filename):
    """Check if the file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/resume')
def resume():
    return render_template('resume.html')

@app.route('/projects')
def projects():
    # Get all projects from the database
    projects_list = project_dal.get_all_projects()
    return render_template('projects.html', projects=projects_list)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # Handle form submission
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')
        
        # In a real application, you would process the form data
        # For now, we'll just flash a success message and redirect
        flash('Thank you for your message! I\'ll get back to you soon.', 'success')
        return redirect(url_for('thankyou'))
    
    return render_template('contact.html')

@app.route('/add_project', methods=['GET', 'POST'])
def add_project():
    if request.method == 'POST':
        # Get form data
        title = request.form.get('title')
        description = request.form.get('description')
        manual_filename = request.form.get('image_filename')
        tech_stack = request.form.get('tech_stack')
        github_link = request.form.get('github_link')
        
        # Validate required fields
        if not title or not description:
            flash('Title and description are required!', 'error')
            return render_template('add_project.html')
        
        # Handle image upload
        image_filename = None
        
        # Check if an image file was uploaded
        if 'image_upload' in request.files:
            file = request.files['image_upload']
            if file and file.filename != '' and allowed_file(file.filename):
                try:
                    # Generate a unique filename to avoid conflicts
                    original_filename = secure_filename(file.filename)
                    file_extension = original_filename.rsplit('.', 1)[1].lower()
                    unique_filename = f"project_{uuid.uuid4().hex[:8]}.{file_extension}"
                    
                    # Save the file
                    file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
                    file.save(file_path)
                    image_filename = unique_filename
                    
                    flash(f'Image "{original_filename}" uploaded successfully!', 'success')
                    
                except Exception as e:
                    flash(f'Error uploading image: {str(e)}', 'error')
                    return render_template('add_project.html')
            elif file and file.filename != '' and not allowed_file(file.filename):
                flash('Invalid file type. Please upload PNG, JPG, JPEG, GIF, or WEBP files only.', 'error')
                return render_template('add_project.html')
        
        # If no file was uploaded but manual filename was provided, use that
        if not image_filename and manual_filename:
            image_filename = manual_filename
        
        try:
            # Add project to database
            project_id = project_dal.add_project(
                title=title,
                description=description,
                image_filename=image_filename,
                tech_stack=tech_stack,
                github_link=github_link
            )
            
            flash(f'Project "{title}" has been added successfully!', 'success')
            return redirect(url_for('projects'))
            
        except Exception as e:
            flash(f'Error adding project: {str(e)}', 'error')
            return render_template('add_project.html')
    
    return render_template('add_project.html')

@app.route('/thankyou')
def thankyou():
    return render_template('thankyou.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5002)
