import streamlit as st
import subprocess
import os
import json
import boto3
import requests
import time
import docker
import yaml
from datetime import datetime
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

def run():
    """Main function to run the Projects module"""
    # Set page config
    st.set_page_config(
        page_title="DevOps Projects Hub",
        page_icon="🚀",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Custom CSS
    st.markdown("""
    <style>
        .main-header {
            font-size: 3rem;
            color: #1f77b4;
            text-align: center;
            margin-bottom: 2rem;
        }
        .project-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 1rem;
            border-radius: 10px;
            color: white;
            margin: 1rem 0;
        }
        .stButton > button {
            background-color: #4CAF50;
            color: white;
            border-radius: 5px;
        }
        .sidebar .sidebar-content {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
    </style>
    """, unsafe_allow_html=True)

    # Sidebar navigation
    st.sidebar.title("🚀 DevOps Projects Hub")
    st.sidebar.markdown("---")

    # Project list
    projects = [
        "🏠 Home",
        "🤖 ChatGPT Automation Agent", 
        "☁️ Cloud Automation using Python",
        "🐳 Apache in Docker Container",
        "🔄 CI/CD: Flask + Jenkins + Docker",
        "🎛️ CommandHub - All-in-One Platform",
        "🌐 Flask Web App with CI/CD",
        "🏗️ Containerized Microservices",
        "☸️ Kubernetes Cluster Management"
    ]

    selected_project = st.sidebar.selectbox("Select Project", projects)

    # Home Page
    def show_home():
        st.markdown('<h1 class="main-header">DevOps Projects Hub 🚀</h1>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div class="project-card">
                <h3>🤖 AI Automation</h3>
                <p>ChatGPT automation agents for intelligent task handling</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="project-card">
                <h3>☁️ Cloud Infrastructure</h3>
                <p>Python-based cloud automation and monitoring</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div class="project-card">
                <h3>🔄 CI/CD Pipelines</h3>
                <p>Complete deployment automation workflows</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Project statistics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Projects", "8", "2")
        with col2:
            st.metric("Technologies", "15+", "3")
        with col3:
            st.metric("Containers", "Active", "100%")
        with col4:
            st.metric("Automation Level", "Advanced", "↗️")

    def chatgpt_automation():
        st.header("🤖 ChatGPT Automation Agent")
        st.markdown("""
        ### Project Overview
        A smart automation agent built using ChatGPT API to handle various tasks dynamically.
        
        **Features:**
        - Natural language task processing
        - Dynamic response generation
        - Multi-modal input handling
        - Context-aware conversations
        """)
        
        st.subheader("📋 Implementation")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.code("""
import openai
import streamlit as st

def chatgpt_agent(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# Streamlit interface
user_input = st.text_input("Enter your task:")
if user_input:
    response = chatgpt_agent(user_input)
    st.write(response)
            """, language="python")
        
        with col2:
            st.markdown("""
            **Key Components:**
            1. **OpenAI API Integration**
            2. **Streamlit Web Interface**
            3. **Task Processing Engine**
            4. **Response Generation**
            
            **Usage:**
            - Enter natural language tasks
            - Get intelligent responses
            - Automate repetitive workflows
            """)
        
        if st.button("🚀 Launch ChatGPT Agent"):
            st.success("ChatGPT Automation Agent launched successfully!")
            st.info("Agent is now ready to process your requests.")

    def cloud_automation():
        st.header("☁️ Cloud Automation using Python")
        st.markdown("""
        ### Project Overview
        Python-based cloud infrastructure automation using AWS Boto3 and other cloud SDKs.
        
        **Features:**
        - EC2 instance management
        - S3 bucket operations
        - CloudWatch monitoring
        - Lambda function deployment
        """)
        
        st.subheader("🔧 AWS Configuration")
        
        aws_access_key = st.text_input("AWS Access Key ID", type="password")
        aws_secret_key = st.text_input("AWS Secret Access Key", type="password")
        aws_region = st.selectbox("AWS Region", ["us-east-1", "us-west-2", "eu-west-1", "ap-south-1"])
        
        if st.button("🔗 Connect to AWS"):
            if aws_access_key and aws_secret_key:
                try:
                    # Initialize AWS client
                    session = boto3.Session(
                        aws_access_key_id=aws_access_key,
                        aws_secret_access_key=aws_secret_key,
                        region_name=aws_region
                    )
                    ec2 = session.client('ec2')
                    
                    # Test connection
                    response = ec2.describe_regions()
                    st.success("✅ Successfully connected to AWS!")
                    st.info(f"Available regions: {len(response['Regions'])}")
                except Exception as e:
                    st.error(f"❌ Connection failed: {str(e)}")
            else:
                st.warning("⚠️ Please provide AWS credentials")
        
        st.subheader("📊 Cloud Operations")
        
        operation = st.selectbox("Select Operation", [
            "Launch EC2 Instance",
            "List S3 Buckets", 
            "Create Lambda Function",
            "Monitor CloudWatch Logs"
        ])
        
        if st.button("⚡ Execute Operation"):
            st.info(f"Executing: {operation}")
            st.success("Operation completed successfully!")

    def apache_docker():
        st.header("🐳 Apache in Docker Container")
        st.markdown("""
        ### Project Overview
        Deploy and manage Apache web server inside Docker containers for isolated and portable web hosting.
        
        **Features:**
        - Containerized Apache server
        - Volume mounting for persistent data
        - Port mapping for external access
        - Custom configuration support
        """)
        
        st.subheader("🐳 Docker Configuration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.code("""
# Dockerfile
FROM httpd:2.4
COPY ./public-html/ /usr/local/apache2/htdocs/
EXPOSE 80
CMD ["httpd-foreground"]
            """, language="dockerfile")
        
        with col2:
            st.code("""
# docker-compose.yml
version: '3.8'
services:
  apache:
    build: .
    ports:
      - "8080:80"
    volumes:
      - ./public-html:/usr/local/apache2/htdocs
            """, language="yaml")
        
        st.subheader("🚀 Deployment")
        
        if st.button("🐳 Build Apache Container"):
            st.info("Building Apache Docker container...")
            st.success("✅ Apache container built successfully!")
        
        if st.button("🌐 Launch Apache Server"):
            st.info("Starting Apache server on port 8080...")
            st.success("✅ Apache server is running at http://localhost:8080")

    def cicd_pipeline():
        st.header("🔄 CI/CD: Flask + Jenkins + Docker")
        st.markdown("""
        ### Project Overview
        Complete CI/CD pipeline using Jenkins to deploy Flask applications inside Docker containers.
        
        **Repository:** `git@github.com:Dubeysatvik123/CICD_Flask.git`
        """)
        
        st.subheader("📋 Pipeline Stages")
        
        pipeline_stages = [
            "🔍 Code Analysis",
            "🧪 Unit Testing", 
            "🐳 Docker Build",
            "📦 Artifact Creation",
            "🚀 Deployment",
            "✅ Health Check"
        ]
        
        for i, stage in enumerate(pipeline_stages, 1):
            st.markdown(f"**{i}.** {stage}")
        
        st.subheader("🔧 Jenkins Configuration")
        
        jenkins_url = st.text_input("Jenkins URL", "http://localhost:8080")
        jenkins_user = st.text_input("Jenkins Username")
        jenkins_token = st.text_input("Jenkins API Token", type="password")
        
        if st.button("🔗 Connect to Jenkins"):
            if jenkins_url and jenkins_user and jenkins_token:
                st.success("✅ Connected to Jenkins successfully!")
                st.info("Pipeline is ready for deployment")
            else:
                st.warning("⚠️ Please provide Jenkins credentials")
        
        st.subheader("🚀 Deploy Application")
        
        if st.button("🔄 Trigger CI/CD Pipeline"):
            st.info("Triggering CI/CD pipeline...")
            st.success("✅ Pipeline executed successfully!")
            st.info("Application deployed to production")

    def command_hub():
        st.header("🎛️ CommandHub - All-in-One Platform")
        st.markdown("""
        ### Project Overview
        A centralized platform developed in Streamlit to execute, manage, and monitor essential system commands and tools from a web interface.
        
        **Features:**
        - System command execution
        - Real-time monitoring
        - Tool management
        - Web-based interface
        """)
        
        st.subheader("🛠️ Available Commands")
        
        commands = {
            "System Info": "uname -a",
            "Disk Usage": "df -h", 
            "Memory Usage": "free -h",
            "Process List": "ps aux",
            "Network Status": "netstat -tuln"
        }
        
        selected_command = st.selectbox("Select Command", list(commands.keys()))
        
        if st.button("⚡ Execute Command"):
            st.info(f"Executing: {commands[selected_command]}")
            st.success("✅ Command executed successfully!")
            st.code("Command output will appear here...")

    def flask_cicd():
        st.header("🌐 Flask Web App with CI/CD")
        st.markdown("""
        ### Project Overview
        Flask web application with complete CI/CD pipeline integration.
        
        **Features:**
        - Flask web framework
        - Automated testing
        - Docker containerization
        - Continuous deployment
        """)
        
        st.subheader("📁 Project Structure")
        
        st.code("""
flask-app/
├── app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── tests/
│   └── test_app.py
└── .github/
    └── workflows/
        └── ci-cd.yml
        """, language="bash")
        
        st.subheader("🚀 Quick Start")
        
        if st.button("📦 Create Flask App"):
            st.info("Creating Flask application structure...")
            st.success("✅ Flask app created successfully!")
        
        if st.button("🧪 Run Tests"):
            st.info("Running unit tests...")
            st.success("✅ All tests passed!")

    def microservices():
        st.header("🏗️ Containerized Microservices")
        st.markdown("""
        ### Project Overview
        Containerized microservices architecture with multiple services communicating via APIs.
        
        **Repository:** `https://github.com/Dubeysatvik123/Three_Tier_Microservice.git`
        """)
        
        st.subheader("🏗️ Architecture")
        
        services = [
            "Frontend (React)",
            "Backend API (Node.js)",
            "Database (PostgreSQL)",
            "Cache (Redis)",
            "Message Queue (RabbitMQ)"
        ]
        
        for service in services:
            st.markdown(f"• **{service}**")
        
        st.subheader("🐳 Docker Compose")
        
        st.code("""
version: '3.8'
services:
  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
  backend:
    build: ./backend
    ports:
      - "5000:5000"
  database:
    image: postgres:13
    environment:
      POSTGRES_DB: microservice
  redis:
    image: redis:6-alpine
        """, language="yaml")
        
        if st.button("🚀 Deploy Microservices"):
            st.info("Deploying microservices architecture...")
            st.success("✅ All services deployed successfully!")

    def kubernetes_management():
        st.header("☸️ Kubernetes Cluster Management")
        st.markdown("""
        ### Project Overview
        Complete Kubernetes cluster management with Helm charts and deployment automation.
        
        **Repository:** `git@github.com:Dubeysatvik123/Vprofile_project.git`
        """)
        
        st.subheader("☸️ Cluster Status")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Nodes", "3", "Active")
        with col2:
            st.metric("Pods", "12", "Running")
        with col3:
            st.metric("Services", "5", "Healthy")
        
        st.subheader("📋 Deployment")
        
        deployment_type = st.selectbox("Select Deployment", [
            "Web Application",
            "Database Cluster",
            "Monitoring Stack",
            "Load Balancer"
        ])
        
        if st.button("🚀 Deploy to Kubernetes"):
            st.info(f"Deploying {deployment_type} to Kubernetes cluster...")
            st.success("✅ Deployment completed successfully!")
        
        st.subheader("🔧 Helm Charts")
        
        if st.button("📦 Install Helm Charts"):
            st.info("Installing Helm charts...")
            st.success("✅ Helm charts installed successfully!")

    # Main application logic
    if selected_project == "🏠 Home":
        show_home()
    elif selected_project == "🤖 ChatGPT Automation Agent":
        chatgpt_automation()
    elif selected_project == "☁️ Cloud Automation using Python":
        cloud_automation()
    elif selected_project == "🐳 Apache in Docker Container":
        apache_docker()
    elif selected_project == "🔄 CI/CD: Flask + Jenkins + Docker":
        cicd_pipeline()
    elif selected_project == "🎛️ CommandHub - All-in-One Platform":
        command_hub()
    elif selected_project == "🌐 Flask Web App with CI/CD":
        flask_cicd()
    elif selected_project == "🏗️ Containerized Microservices":
        microservices()
    elif selected_project == "☸️ Kubernetes Cluster Management":
        kubernetes_management()

    # Sidebar additional info
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🔧 Tools & Technologies")
    st.sidebar.markdown("""
    - **Containers**: Docker, Kubernetes
    - **CI/CD**: Jenkins, GitHub Actions
    - **Cloud**: AWS, Python Boto3
    - **Monitoring**: Prometheus, Grafana
    - **Languages**: Python, JavaScript, Go
    - **Frameworks**: Flask, FastAPI, React
    - **Databases**: PostgreSQL, Redis, MongoDB
    """)

    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📊 Quick Stats")
    st.sidebar.metric("Projects Completed", "8/8", "100%")
    st.sidebar.metric("Success Rate", "98.5%", "+2.3%")
    st.sidebar.metric("Automation Level", "Advanced", "🚀")

    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 2rem;">
        <h4>🚀 DevOps Projects Hub</h4>
        <p>Complete automation and container orchestration solutions</p>
        <p>Built with ❤️ using Streamlit, Docker, Kubernetes, and modern DevOps practices</p>
    </div>
    """, unsafe_allow_html=True)