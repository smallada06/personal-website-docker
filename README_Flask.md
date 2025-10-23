# Sphoorthi Malladad - Personal Portfolio Website (Flask Version)

A Flask-based personal portfolio website showcasing the professional journey of Sphoorthi Malladad, an Information Systems graduate student at Kelley School of Business, Indiana University.

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation and Setup

1. **Extract the zip file**
   ```bash
   unzip flask_personal_website.zip
   cd flask_personal_website
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On macOS/Linux:
   source venv/bin/activate
   
   # On Windows:
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser** and navigate to:
   ```
   http://localhost:5001
   ```

## 📁 Project Structure

```
flask_personal_website/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── templates/              # Jinja2 templates
│   ├── base.html          # Base template with navigation
│   ├── index.html         # Homepage
│   ├── about.html         # About Me page
│   ├── resume.html        # Resume/CV page
│   ├── projects.html      # Projects showcase
│   ├── contact.html       # Contact form
│   └── thankyou.html      # Form submission confirmation
├── static/                 # Static files
│   ├── css/
│   │   └── styles.css     # Main stylesheet
│   ├── images/            # Image assets
│   │   ├── Headshot_iu.jpeg
│   │   ├── IMG_0484.jpg
│   │   ├── IMG_5277.jpg
│   │   ├── IMG_9588.JPG
│   │   └── IMG_cupcake.jpg
│   └── Resume.pdf         # PDF resume
```

## 🌟 Features

- **Flask Framework**: Clean, maintainable Python web application
- **Jinja2 Templates**: Dynamic HTML rendering with template inheritance
- **Responsive Design**: Optimized for desktop, tablet, and mobile devices
- **Contact Form**: Functional contact form with Flask backend
- **Static File Serving**: Efficient serving of CSS, images, and documents
- **SEO Optimized**: Meta tags and structured data

## 🛠️ Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Template Engine**: Jinja2
- **Styling**: Custom CSS with modern features
- **Font**: Inter (Google Fonts)

## 📄 Routes

- `/` - Homepage
- `/about` - About Me page
- `/resume` - Resume/CV page
- `/projects` - Projects showcase
- `/contact` - Contact form (GET/POST)
- `/thankyou` - Form submission confirmation

## 🔧 Customization

To customize the website for your own use:

1. **Update personal information** in the templates
2. **Replace images** in `static/images/`
3. **Update the resume PDF** in `static/Resume.pdf`
4. **Modify styles** in `static/css/styles.css`
5. **Update contact links** and social media URLs

## 📞 Contact Information

- **Email**: smallada@iu.edu
- **LinkedIn**: [Sphoorthi S Malladad](https://www.linkedin.com/in/sphoorthi-s-malladad)
- **GitHub**: [sphoorthimalladad](https://github.com/smallada06/PersonalWebsite)

## 📝 License

© 2025 Sphoorthi Malladad – All rights reserved.

---

*This portfolio was converted from a static HTML website to a Flask application, showcasing both technical skills and professional experience in Information Systems.*
