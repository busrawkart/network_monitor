# Network Monitor

A local network and security monitoring system built with Python, Flask, and PostgreSQL.

## Overview

Network Monitor is a Windows-based application that collects system event logs and network connection information, detects potential security threats, and displays monitoring data through a web dashboard.

## Features

- Collects Windows Event Logs (Security, System, Application).
- Monitors network connections.
- Tracks agent status.
- Stores monitoring data in PostgreSQL.
- Detects security events using predefined rules.
- Provides a web dashboard with search and filtering.

## Technologies

- **Backend:** Python, Flask
- **Database:** PostgreSQL
- **Agent:** Python, pywin32, psutil
- **Frontend:** HTML, CSS, JavaScript
- **Version Control:** Git, GitHub

## Project Structure

```text
network_monitor/
├── agent/
├── backend/
├── frontend/
└── README.md
```

## Security Detection Rules

- Brute Force Detection
- Account Lockout Detection
- Privileged Group Change
- Successful Login After Failures
- New User Account Detection

## Running the Project

1. Configure the PostgreSQL database.
2. Install backend dependencies.
3. Start the Flask backend.
4. Configure and start the Windows agent.
5. Open the frontend using a local development server.

## Project Scope

This project focuses on local Windows event monitoring, network connection tracking, and rule-based security analysis.

Developed as part of a Computer Engineering Software Internship.