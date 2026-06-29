from django.shortcuts import render


def index(request):
    context = {
        'name': 'Nahla R H',
        'title': 'Python Developer',
        'tagline': 'A quick learner, adaptable, and committed fresher with strong foundational skills in frontend and backend development. Ready to build impactful solutions.',
        'email': 'nahlarhassan24@gmail.com',
        'phone': '7593929893',
        'github': 'github.com/nahla-hassan',
        'linkedin': 'linkedin.com/in/nahla-hassan',

        'about': (
            "I am Nahla R H, a passionate and dedicated Python Developer with a strong "
            "foundation in both frontend and backend technologies. As a quick learner "
            "and adaptable individual, I thrive on exploring new challenges and "
            "implementing innovative solutions. My journey in development is driven by a "
            "commitment to building impactful and efficient applications."
            "\n\n"
            "I possess foundational skills that enable me to contribute effectively to "
            "diverse projects. My enthusiasm for coding and problem-solving fuels my "
            "desire to continuously grow and contribute meaningfully to a dynamic team. "
            "I am always eager to deepen my knowledge and apply my abilities to real-world scenarios."
        ),

        'education': [
            {
                'degree': 'BCA',
                'full': 'Bachelor of Computer Applications',
                'institution': 'University of Calicut',
                'duration': '2021 – 2024',
                'highlights': 'Programming fundamentals, web development basics, database concepts, and application design.',
            },
            {
                'degree': 'MCA',
                'full': 'Master of Computer Applications',
                'institution': 'Postgraduate degree in computer applications',
                'duration': '2024 – 2026',
                'highlights': 'Advanced software development, full-stack application building, data structures, and modern development practices.',
            },
        ],

        'skills': {
            'Frontend': ['HTML5 & CSS3', 'Bootstrap', 'JavaScript & jQuery', 'React.js'],
            'Backend': ['Python', 'Flask & Django', 'REST APIs', 'Authentication'],
            'Database': ['PostgreSQL', 'SQLite', 'SQL', 'Django ORM'],
            'Tools & Testing': ['Git & GitHub', 'VS Code', 'Postman', 'Unit Testing & Django TestCase'],
        },

        'services': [
            {'icon': '🎨', 'title': 'Web Design', 'desc': 'Clean, modern, responsive UI designs focused on user experience and visual clarity.'},
            {'icon': '💻', 'title': 'Web Development', 'desc': 'Building full-featured websites with modern frameworks and industry best practices.'},
            {'icon': '⚙️', 'title': 'Software Development', 'desc': 'End-to-end application development with scalable, maintainable architecture.'},
            {'icon': '🐍', 'title': 'Python Development', 'desc': 'Backend solutions using Python, Flask, and Django for robust server-side logic.'},
            {'icon': '🔧', 'title': 'Backend Development', 'desc': 'RESTful APIs, database management, and authentication systems for scalable applications.'},
            {'icon': '🚀', 'title': 'Full Stack Development', 'desc': 'Complete frontend and backend integration with REST APIs and seamless data flow.'},
        ],

        'projects': [
            {
                'name': 'ClassCrest',
                'subtitle': 'Classroom Management System',
                'desc': 'A platform for managing classes, assignments, and student performance with role-based dashboards for teachers and students.',
                'features': ['Secure Authentication', 'Assignment Management', 'Role-Based Dashboards'],
                'role': 'Frontend development, API creation, and database design.',
                'stack': ['Bootstrap', 'Django', 'MySQL', 'SQLite'],
                'emoji': '🎓',
            },
            {
                'name': 'Life Track',
                'subtitle': 'Personal Habit & Goal Tracker',
                'desc': 'An intuitive application designed to help users cultivate positive habits, set achievable goals, and visualize their personal growth journeys.',
                'features': ['Customizable Habit Tracking', 'Smart Goal Setting', 'Interactive Progress Dashboards', 'Daily Reminders & Notifications'],
                'role': 'Led full-stack development, focusing on the responsive UI, robust API endpoints, and efficient database design.',
                'stack': ['React.js', 'Flask', 'PostgreSQL'],
                'emoji': '📈',
            },
        ],

        'internships': [
            {
                'role': 'Python Full Stack Developer Intern',
                'company': 'Techolas Technologies, Kochi',
                'period': 'June 2025 – March 2026',
                'tasks': [
                    'Built full-stack web application modules using Python, Django, React, and Bootstrap.',
                    'Worked on complete development lifecycle from database design to frontend deployment.',
                    'Developed REST APIs and component-based frontend using React.',
                    'Created responsive, cross-browser compatible user interfaces.',
                    'Gained hands-on experience with real-world development workflows under mentorship.',
                ],
            },
            {
                'role': 'Python Django Developer Intern',
                'company': 'Futura Labs, Calicut',
                'period': 'February 2025 (2 weeks)',
                'tasks': [
                    'Developed REST API endpoints for an internal dashboard.',
                    'Implemented user authentication and full CRUD operations using Django and PostgreSQL.',
                    'Designed relational database schemas using Django ORM.',
                    'Wrote unit tests to ensure data integrity and application reliability.',
                ],
            },
            {
                'role': 'Python Flask Developer Intern',
                'company': 'Riss Technologies, Thrissur',
                'period': 'January 2025 (2 weeks)',
                'tasks': [
                    'Built feature pages end-to-end using Flask routes and SQLite for data persistence.',
                    'Implemented JavaScript-based client-side validation for clean form submissions.',
                    'Diagnosed and fixed UI/UX bugs before release.',
                    'Improved user interaction flow through frontend enhancements.',
                ],
            },
        ],
    }
    context['about_paragraphs'] = [p.strip() for p in context['about'].split('\n\n') if p.strip()]
    return render(request, 'portfolio/index.html', context)
