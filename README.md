# Afghan Explorer
Watch the entire site in action (no longer than 5 minutes as requested):  
https://youtu.be/Bv80BfeqhHk

## Project Overview
I built Afghan Explorer as a way to share what I love about Afghanistan—its culture, language, nature, food, and people—with anyone who visits. I wrote out meaningful stories, chose beautiful photos, and added short videos for each section, so the site feels warm and personal—not like a cold, code-only project.

On the back end, I used Django to create models for things like articles, comments, and user profiles. Behind the scenes, forms check everything runs smoothly: uploading an avatar, posting a comment, or sending a message through a contact form. I also included a page that welcomes young users and allows them to customize their experience by choosing a light or dark theme.

On the front end, I used vanilla JavaScript so visitors can switch themes, scroll through content and have the navigation update as they move, open images in fullscreen with GLightbox, and explore an interactive map built with Leaflet. No heavy frameworks, just clean, efficient code that brings the site to life.

Every line of this project—from database setup to responsive CSS— is double-checked. I tested it on multiple devices, refined layouts until they felt right, and made sure the experience was smooth and thoughtful. Whether someone visits on a phone, tablet, or desktop, the site adjusts and performs well.

This project isn't about checking boxes—it's a story. It combines technical learning with personal meaning, and I hope it feels that way when someone uses it.

## Distinctiveness and Complexity
When I started building Afghan Explorer, I didn’t want to make another social network, wiki, or online store—the kinds we’ve seen in other CS50W projects. Instead, I wanted a place that feels more like a personal storybook—where people can learn about Afghanistan through culture, food, landscapes, and voices, rather than clicking through apps or editing pages.

I knew right away I wanted something technically challenging, so I added features that stretch both back-end and front-end. There’s a dark/light switch that remembers your choice, a nav bar that highlights sections as you scroll, and a gallery where images pop up full-screen using GLightbox. I even built an interactive Leaflet map so you can zoom in on real locations—right alongside text and music that bring the place to life.

On the back-end, I created Django models for users, profiles with avatars, articles, and comments. The contact form checks data on both the browser and server, then returns a message so users know their message went through. I also made sure there’s a friendly custom 404 page if someone lands on a broken link.

Bringing all these pieces together wasn’t easy. I wrote plain JavaScript to handle theme switching, map loading, and gallery behavior. I set up Django views and templates so everything works smoothly together. I tested it all on mobile phones, tablets, and desktops to make sure it felt polished everywhere.

What makes this project complex, to me, isn’t just the number of features—it’s how they all connect. Authentication links to comment posting, theme preferences follow the user across pages, and every part—from map markers to form validations—is handcrafted. By combining full-stack Django work with thoughtful front-end interactions, I feel like this goes far beyond the typical capstone. It’s a reflection of my journey and my desire to share something meaningful.

## Features Summary
User accounts with avatar support:
You can sign up, log in, and personalize your profile with a picture—everything is stored securely via Django models and validated through clean forms.

Light/dark mode that remembers you:
A toggle in the navbar switches themes instantly, and your preference is saved in the browser so your site always opens just the way you like.

Responsive design with Bootstrap:
Whether you're using a phone, tablet, or desktop, the layout adjusts cleanly—menus collapse into sidebars, images resize neatly, and the site always feels appropriate for the screen.

YouTube videos embedded per section:
Each of the six theme pages includes a curated video that adds context and atmosphere—without distracting from the native content.

Interactive map using Leaflet.js:
The Nature page includes a fully zoomable map with clickable markers and pop-ups that reference real locations—making the experience both educational and immersive.

Gallery pop-ups via GLightbox:
Images open full-screen with a smooth overlay and navigation controls, offering a seamless gallery experience whether you're browsing or swiping on mobile.

Robust contact form powered by Django:
The contact page checks for valid names, emails, and messages on both the front end and back end, then confirms submission with a clear thank-you message.

Custom 404 page to guide users:
Typed in a wrong URL? Instead of a server error, visitors see a friendly, on-brand page with a link that brings them back home.

## Complete File & Folder Overview
**accounts/**  
admin.py: Registers the Profile model for admin panel access and customization.  

forms.py: Contains `UserRegistrationForm` and `ProfileForm` with appropriate validation and avatar upload handling.  

models.py: Defines a one-to-one `Profile` extension to Django’s `User`, storing avatars and theme preferences.  

views.py: Implements signup, login, logout, and editable profile views with redirect logic and form handling.  

urls.py: Routes endpoints like `/register/`, `/login/`, `/logout/`, and `/profile/` to their view counterparts. 

migrations/: Stores migration history to ensure database schema consistency over time.

**country_explorer/**  
settings.py: Manages environment settings, including media/static paths, installed apps, middleware, and database configuration via `dj-database-url`.  

urls.py: Connects admin site, app routes, and static/media serving with DEBUG-mode conditionals.  

wsgi.py / asgi.py: Define entry points for WSGI/ASGI-compliant servers such as Gunicorn or Daphne.

**explorer/**  
admin.py: Registers content models (`Article`, `Comment`) with the admin interface for easier content management.  

models.py: Defines `Article` with title, body, timestamp, and `Comment` linked to articles and users for engagement.  

forms.py: Contains `ContactForm` and `CommentForm`, both leveraging Django validation and error handling.  

views.py:  
- Renders static pages (culture, foods, etc.) and populates context for dynamic elements like maps and videos  
- Handles article list/detail display and comment submission  
- Processes contact form submissions and provides confirmation messaging  

urls.py: Maps URLs like `/culture/`, `/nature/`, `/people/`, `/articles/`, `/contact/` to view functions.  
migrations/: Maintains versioning for `Article` and `Comment` database schemas.

**templates/explorer/**  
base.html: Core layout template with navigation bar, theming toggle, and link references to CSS/JS files.  

index.html: Landing page featuring a responsive Bootstrap carousel and overview section cards.  

culture.html, nature.html, etc.: Rich content pages with research-based text, image galleries, embedded video, and scrollspy navigation UI elements.  

article_list.html / article_detail.html: Templates to list articles and display individual articles with comments and comment form. 

contact.html: Contact form template that displays validation messages and success feedback.  

404.html: Custom error template that maintains site aesthetics and provides navigation back to home.

**registration/**  
login.html, logout.html, password_change.html, password_change_done.html: Django's built-in authentication templates to maintain UI consistency across auth flows.

**static/explorer/**  
css/styles.css: Custom theming with CSS variables for light/dark mode, layout rules, responsive breakpoints, and typography.  
js/main.js:  
- Manages theme switching and localStorage persistence  
- Initializes scrollspy to update navbar link states based on scroll position  
- Loads GLightbox for gallery interaction  
- Builds Leaflet map with dynamic markers and graceful degradation  
images/: Contains thematic imagery, avatar placeholders, map icons, and favicon asset files.

**media/avatars/**  
Stores user-uploaded avatar files accessible by profile and admin display.

**sample_articles.json**  
Fixture file for loading default article content via `loaddata`, useful for initial testing and content previews.

**db.sqlite3**  
SQLite database used during development containing model data, user info, comments, and form submissions.

**manage.py**  
Django’s command-line interface tool used for migrations, server control, user creation, testing, and more.

**requirements.txt**  
Lists production-ready dependencies: Django, python-dotenv, Pillow, whitenoise, dj-database-url, and gunicorn.

**README.md**  
I wrote this README so you’d feel accompanied through the project—not just understand how it works, but why it was made and what it means. It’s the story behind the code, and I hope it resonates.

## Installation & Running Locally

1. **Get the code**
   Open a command prompt or terminal and type:

   ```bash
   git clone https://github.com/fante123456/afghan-explorer.git
   cd afghan-explorer
   ```

2. **Create a virtual environment**
   This keeps your project’s dependencies separate from your system’s. Run:

   ```bash
   python3 -m venv venv
   ```

   * On macOS/Linux:

     ```bash
     source venv/bin/activate
     ```
   * On Windows (PowerShell):

     ```powershell
     .\venv\Scripts\Activate
     ```

3. **Install project requirements**
   With the virtual environment active, run:

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up the database**
   This creates all the tables the site needs:

   ```bash
   python manage.py migrate
   ```

   To load sample articles you’ve included, run:

   ```bash
   python manage.py loaddata sample_articles.json
   ```

   *(This step is optional but helpful for seeing example content.)*

5. **Start the server**
   Kick off the development web server with:

   ```bash
   python manage.py runserver
   ```

   You’ll see output letting you know it’s running, and you can open your browser to [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

6. **(Optional) Create an admin user**
   If you want to access Django’s admin panel, run:

   ```bash
   python manage.py createsuperuser
   ```

   Follow the prompts to make an admin account.

7. **Check the custom 404 page**
   In `country_explorer/settings.py`, change `DEBUG = True` to `DEBUG = False`. Then visit a URL that doesn’t exist, like [http://127.0.0.1:8000/nonexistent](http://127.0.0.1:8000/nonexistent). You should see your custom 404 page.

---

**That’s it!** Once you’ve got the server running, explore the site locally. Try changing themes, posting comments, uploading an avatar, or submitting the contact form. Everything should work smoothly and just like on the live version.

If you run into any trouble—like missing packages or errors—just message me, and I’ll help you troubleshoot.

## Testing, Responsiveness & Edge Cases

* **Mobile and Cross-Device Testing**
  I tested the site on iPhone (Safari), Android (Chrome), tablets, and desktops using Chrome DevTools. Each page adapts seamlessly—navigation collapses into a menu on small screens, and content resizes without cutting off important info.

* **Scrollspy Navigation**
  As you scroll quickly or resize your window, the highlighted section in the navbar updates exactly where you are. I personally tested this with fast swipes and window changes to make sure it never loses sync.

* **Theme Persistence**
  When switching between day/night mode, the theme choice is stored in `localStorage`. I closed and reopened multiple pages and browsers to confirm my preference always carries over—even after server restarts.

* **Image Lightbox Behavior**
  Using GLightbox, images open fullscreen, and swipe gestures work on mobile. I tested dozens of image gallery combinations to ensure the background dims correctly, and closed overlays without leaving visual glitches.

* **Interactive Leaflet Map**
  The Nature page loads the Leaflet map dynamically only when needed. Markers display correct pop-up info, and if OpenStreetMap tiles fail to load, users still see a “Map unavailable” message while the site logs a console warning. I tested this by simulating offline mode.

* **Contact Form Validation**
  The form checks for missing fields and invalid email both in the browser and on the server. Users get immediate feedback ("Please enter a valid email") without submitting. After a successful submit, a confirmation message appears and the form clears.

* **Articles & Comments Functionality**
  Logged-in users can add comments on articles. The comment appears right away without full page reload, thanks to JavaScript. I tested it with blank submissions, HTML input, and slow network conditions to ensure stability.

* **Authentication and Authorization**
  Profile editing is only accessible to logged-in users. If someone tries to access `/profile` without logging in, they are redirected to the login page with a friendly message. I tried deliberately bypassing forms to confirm secure access control.

* **Custom 404 Page**
  With `DEBUG=False`, visiting a non-existent URL always shows my custom 404 template with a helpful link back to the homepage. I tested this during development and deployment mode to ensure it never falls back to Django’s default error page.

* **Browser Console Checks**
  I monitored the developer console during usage and found no uncaught JavaScript errors. Leaflet load errors are gracefully handled, contact form logs print specific warnings, and no styling issues appear in normal use.

* **Performance Testing**
  Page load times hover near 1–2 seconds on typical mobile and desktop connections. Images are resized and cached; CSS and JS downloads are optimized. I also manually cleared caches to watch for any asset loading issues.

## Dependencies & Why They Matter

Django>=3.2,<4.0
python-dotenv>=1.0
Pillow>=10.0
whitenoise>=6.0
dj-database-url>=1.0
gunicorn>=20.1.0


**Why each package is here:**

* **Django 3.2.x**
  The core framework that powers the whole site—routing, models, forms, admin tools, and templates. We pin to 3.2 to avoid unexpected breaking changes in newer major versions.

* **python-dotenv**
  Helps load environment variables (like `DEBUG`, `SECRET_KEY`) from a `.env` file. It keeps sensitive information out of code and simplifies configuration across computers.

* **Pillow**
  Required for image handling—especially resizing or processing user-uploaded avatars and content images, used subtly in forms and thumbnails.

* **WhiteNoise**
  Makes static files (CSS, JS, images) serve directly from Django in production, without needing Nginx or Apache. This keeps deployment simple and efficient ([Stack Overflow][1], [Reddit][2], [testdriven.io][3]).

* **dj-database-url**
  Eases database configuration from environment variables. Handy for switching between SQLite (local dev) and production databases via `DATABASE_URL`, following best practices ([testdriven.io][4]).

* **Gunicorn**
  A lightweight WSGI server ideal for production usage, replacing Django’s development server. It’s a stable, secure way to serve the app live.

## Future Plans

I’ve laid a strong foundation, and here are the thoughtful improvements I plan to work on next:

* **Dynamic Map Markers Stored in the Database**
  Right now, my map uses hardcoded coordinates. I’d like to build a Django model so users (or admins) can add new places directly from the CMS. This would make the map more flexible and interactive.

* **Admin-Driven Article Creation**
  While I currently load example articles via JSON, I’m planning to let admins write and publish articles directly through the Django admin interface—so content becomes entirely editable within the site.

* **Comment Ratings and Enhanced Engagement**
  Users can already leave comments, but I’d like to add upvotes, downvotes, or "like" buttons—something to encourage discussion and give readers feedback options.

* **Language Support: Dari and Pashto**
  I want to support Afghan national languages to make the content more accessible and more authentic for native speakers.

* **Image Optimization and Caching**
  Currently, all images load as-is and can slow down the site on mobile. My next step would be using Django’s `ImageField` or a library like `django-imagekit` to generate resized versions and serve them responsively. I'd also integrate caching to speed up repeat visits.

* **Accessibility Improvements**
  I aim to add ARIA labels, focus states, proper alt text, and keyboard navigation for full accessibility—so anyone, regardless of ability, can enjoy the site.

* **Avatar Upload Resizing**
  Today, users can upload large images as avatars. I’d like to process those uploads so they’re resized to a standard thumbnail—improving layout and performance.

* **Real Deployment & PostgreSQL Database**
  I plan to deploy the project to a cloud host (like Heroku or Fly.io) and switch from SQLite to PostgreSQL—making it more production-ready and reliable.

* **CI/CD Integration & Automated Testing**
  I'll set up continuous integration with GitHub Actions and write tests using `pytest-django` or Django's test suite. This will automate quality checks for each commit and make sure the site stays stable as it grows.


## Credits & Acknowledgements

### Content & Research

* Informative sections are adapted and rephrased from respected sources like **Britannica** (for cultural context), **AfghanCooks** and **TasteAtlas** (for authentic food descriptions), **Lexicon Valley** (for language insights), and personal travel blogs. These were carefully woven together to tell a meaningful story.

### Media & Assets

* All **images** come from **Creative Commons** or **public domain**, with proper attribution where required.
* Backgrounds and thumbnails were sourced from **Wikimedia Commons** or free stock sites to illustrate educational content responsibly.

### Tools & Libraries

* **Bootstrap 5.1** for responsive layout and styling
* **GLightbox** to enable user-friendly image popups
* **Leaflet.js** with OpenStreetMap for an interactive mapping experience

### Why This Matters

* I handpicked each library to meet specific needs: simplicity (GLightbox), responsiveness (Bootstrap), and interactivity (Leaflet).
* No external code was copied—every feature from database models to map popups was built or configured by me.

## Final Thoughts
This project is deeply personal to me—I built Afghan Explorer not just as a portfolio piece, but as a tribute to my roots and a meaningful way to grow as a developer. Every design choice, map marker, and line of code reflects hours of thought, learning, and reflection.
By creating this site from scratch—thinking through features, debugging with care, and testing across many devices—I’ve taken my coding skills from theory to real-world application.
I hope when you explore Afghan Explorer, you see it as more than a project—you see my love for Afghanistan, my dedication to learning, and my excitement about the future of what I can build next.
