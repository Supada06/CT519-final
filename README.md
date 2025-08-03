# Final Exam Project

This project is a web application built using Flask, Docker, and Docker Compose. It serves as a personal portfolio for a student, showcasing their research and providing a platform to manage references.

## Project Structure

The project is organized as follows:

```
finalexam
├── app
│   ├── templates
│   │   ├── index.html         # Landing page with links to other pages
│   │   ├── about.html         # Personal information about the student
│   │   ├── myresearch.html     # Research summary and references
│   │   └── reference.html      # Manage references (Add/Edit/Delete)
│   ├── static                 # Static files (CSS, JS, images)
│   ├── __init__.py           # Application initialization
│   └── routes.py             # Route definitions for the application
├── Dockerfile                 # Instructions to build the Docker image
├── docker-compose.yml         # Docker Compose configuration
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation
```

## Features

- **Landing Page**: Displays the student's name, ID, and links to other sections of the application.
- **About Page**: Contains personal details and images of the student.
- **Research Page**: Summarizes the student's research and lists references in IEEE format, with links to PDF files.
- **References Management**: Allows users to add, edit, or delete reference entries.

## Setup Instructions

1. **Clone the Repository**:
   ```bash
   git clone <repository-url>
   cd finalexam
   ```

2. **Build and Run the Application**:
   Make sure you have Docker and Docker Compose installed. Then run:
   ```bash
   docker-compose up --build
   ```

3. **Access the Application**:
   Open your web browser and navigate to `http://FinalExam.Your_domain`.

## Additional Information

- Ensure that you have set up your domain with Cloudflare and pointed it to the Elastic IP of your AWS EC2 instance.
- The application is designed to be easily extendable and can be modified to include additional features as needed.

## License

This project is licensed under the MIT License - see the LICENSE file for details.