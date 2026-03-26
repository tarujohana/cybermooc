# Cyber Security Base Project 1

This project is a simple note-taking web application built with Django. Users can register, log in, and create personal notes. Each note should only be visible to its creator, and users should not be able to access other users’ notes. Administrators have elevated privileges and broader access to data.
The purpose of this application is to demonstrate five different security flaws from the OWASP Top 10:2021 list. Each vulnerability is intentionally included in the code, and the corresponding fixes are provided as commented-out code.

# Implemented Vulnerabilities

The following OWASP Top 10:2021 vulnerabilities are demonstrated:

A01: Broken Access Control
A03: Injection (SQL Injection)
A05: Security Misconfiguration
A07: Identification and Authentication Failures
A09: Security Logging and Monitoring Failures

# Features
User registration and login
Personal note creation and deletion
Search functionality
Admin panel view

# Installation
- clone the repository
- install dependencies: pip install django
-  Apply migrations: python manage.py migrate
-  Run development server: python manage.py runserver
