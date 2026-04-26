# AI SOC Cybersecurity Threat Detection Dashboard

A cybersecurity monitoring system that analyzes server log data and detects potential threats such as brute force attacks, suspicious login behavior, and anomalous activity using machine learning.

## Project Overview

This project simulates a Security Operations Center (SOC) monitoring tool. It processes server logs and visualizes security insights through an interactive dashboard.

The system helps identify suspicious patterns in login activity and detects anomalies using machine learning techniques.

## Features

- Brute Force Attack Detection
- Suspicious Login Monitoring
- AI-Based Anomaly Detection
- Interactive Security Dashboard
- Upload and Analyze Custom Log Files
- Visualizations of login attempts and system activity

## Technologies Used

- Python
- Pandas
- Streamlit
- Plotly
- Scikit-learn

## Machine Learning

The system uses an anomaly detection model based on the concept of :contentReference[oaicite:0]{index=0} to identify unusual behavior in network activity.

## Dashboard Capabilities

The dashboard provides:

- Security metrics overview
- Login attempts analysis
- Brute force attack alerts
- AI-based anomaly detection
- Interactive visualizations
- Raw log data inspection

## Dataset

The dataset contains simulated security logs including:

- Timestamp
- IP address
- User action
- Login status

A script is included to generate realistic log data for testing purposes.

## How to Run the Project

Install dependencies:

pip install -r requirements.txt

Run the dashboard:

streamlit run app.py

## Future Improvements

- Real-time log monitoring
- Global attack source visualization
- Integration with SIEM platforms
- Advanced threat classification models

## Author

Nouf Alshehri
Computer Science Graduate interested in Cybersecurity and Data Analysis.
screenshots/dashboard.png
screenshots/anomaly_detection.png