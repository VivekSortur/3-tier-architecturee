# 3-Tier Architecture on AWS

Flask App deployed on AWS using 3-Tier Architecture.
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/68744eb5-17c9-46b0-b9ec-899251c07133" />



# Architecture Flow
User -> ALB -> EC2 (Flask App) -> RDS (MySQL)

# Tiers

# 1. Presentation Tier
- Application Load Balancer (ALB)
- Receives user traffic and forwards to EC2

# 2. Application Tier
- EC2 Instance + Flask App + Auto Scaling Group
- Handles business logic

# 3. Data Tier
- RDS MySQL Database
- Stores application data

# Tech Stack
- Flask, Python
- EC2, ALB, ASG, RDS
- VPC, Security Groups

# API Endpoints
- `/` - Home Page
- `/health` - ALB Health Check
- `/db` - Database Connection Check

# Run Locally
```bash
pip install -r requirements.txt
python app.py
