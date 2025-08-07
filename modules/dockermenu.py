import streamlit as st
import subprocess
import pandas as pd
import json
import time
import requests
import os
from typing import List, Dict, Any, Optional

def run_docker_command(command: str) -> tuple[bool, str]:
    """Execute Docker command and return success status and output"""
    try:
        result = subprocess.run(command.split(), capture_output=True, text=True, timeout=30)
        return result.returncode == 0, result.stdout + result.stderr
    except subprocess.TimeoutExpired:
        return False, "Command timed out"
    except Exception as e:
        return False, str(e)

def get_containers() -> List[Dict[str, Any]]:
    """Get list of Docker containers"""
    try:
        result = subprocess.run(['docker', 'ps', '-a', '--format', 'json'], 
                              capture_output=True, text=True)
        containers = []
        for line in result.stdout.strip().split('\n'):
            if line:
                try:
                    containers.append(json.loads(line))
                except:
                    pass
        return containers
    except:
        return []
    
def get_images() -> List[Dict[str, Any]]:
    """Get list of Docker images"""
    try:
        result = subprocess.run(['docker', 'images', '--format', 'json'], 
                              capture_output=True, text=True)
        images = []
        for line in result.stdout.strip().split('\n'):
            if line:
                try:
                    images.append(json.loads(line))
                except:
                    pass
        return images
    except:
        return []

def show_docker_advanced():
    st.header("⚙️ Advanced Docker Tasks")
    st.markdown("""
    ### 1. Run systemd/systemctl in Docker
    - Use a systemd-enabled base image (e.g., `phusion/baseimage`, `centos/systemd`)
    - Example Dockerfile:
    ```Dockerfile
    FROM centos/systemd
    CMD ["/usr/sbin/init"]
    ```
    - Run with: `docker run --privileged -v /sys/fs/cgroup:/sys/fs/cgroup:ro -d <image>`
    """)
    st.markdown("---")
    st.markdown("""
    ### 2. Run GUI Apps in Docker
    - Use X11 forwarding:
    ```bash
    docker run -e DISPLAY=$DISPLAY -v /tmp/.X11-unix:/tmp/.X11-unix <image>
    ```
    - For Wayland: use `-e WAYLAND_DISPLAY` and mount `/run/user/$(id -u)/wayland-0`
    """)
    st.markdown("---")
    st.markdown("""
    ### 3. Sound Card Access in Docker
    - Mount `/dev/snd` and use PulseAudio:
    ```bash
    docker run --device /dev/snd -e PULSE_SERVER=unix:${XDG_RUNTIME_DIR}/pulse/native -v ${XDG_RUNTIME_DIR}/pulse/native:${XDG_RUNTIME_DIR}/pulse/native <image>
    ```
    """)
    st.markdown("---")
    st.markdown("""
    ### 4. Docker-in-Docker (DIND)
    - Use the official `docker:dind` image:
    ```bash
    docker run --privileged -d docker:dind
    ```
    """)
    st.markdown("---")
    st.markdown("""
    ### 5. Apache in Docker
    - Example Dockerfile:
    ```Dockerfile
    FROM httpd:2.4
    COPY ./public-html/ /usr/local/apache2/htdocs/
    ```
    - Build and run:
    ```bash
    docker build -t my-apache .
    docker run -d -p 8080:80 my-apache
    ```
    """)
    st.markdown("---")
    st.markdown("""
    ### 6. Run Any Tool/Tech in Docker
    - Use a generic base image (e.g., `ubuntu`, `python`, `node`) and install your tool in the Dockerfile.
    - Example:
    ```Dockerfile
    FROM python:3.10
    RUN pip install numpy pandas
    CMD ["python3"]
    ```
    """)
    st.markdown("---")
    st.markdown("""
    ### 7. Run Regression/Flask/Menu-based Python in Docker
    - Place your Python project in the Docker context, add requirements.txt, and set CMD to your entrypoint.
    - Example:
    ```Dockerfile
    FROM python:3.10
    WORKDIR /app
    COPY . .
    RUN pip install -r requirements.txt
    CMD ["python3", "main.py"]
    ```
    """)
    st.markdown("---")
    st.markdown("""
    ### 8. Firefox in Docker (with GUI)
    - Use `jess/firefox` or similar image:
    ```bash
    docker run -e DISPLAY=$DISPLAY -v /tmp/.X11-unix:/tmp/.X11-unix jess/firefox
    ```
    """)

def run():
    """Main function to run the Docker menu module"""
    
    # Initialize session state
    if 'docker_page' not in st.session_state:
        st.session_state.docker_page = 'home'

    # Header
    st.markdown("""
    <div style="background: linear-gradient(90deg, #1f4e79, #2980b9); padding: 2rem; border-radius: 10px; margin-bottom: 2rem; text-align: center;">
        <h1 style="color: white; margin: 0; font-size: 2.5rem;">🐳 DOX - The Docker Automation Tool</h1>
        <p style="color: #ecf0f1; font-size: 1.2rem; margin: 0;">AI-powered Docker management interface</p>
    </div>
    """, unsafe_allow_html=True)

    # Sidebar navigation
    with st.sidebar:
        st.markdown("## 🚀 Navigation")
        page = st.radio(
            "Select Page:",
            ["🏠 Home", "📦 Container Management", "🔄 Docker Compose", "📄 Dockerfile Generator", "🤖 AI Assistant", "📊 System Info", "⚙️ Advanced Tasks"],
            index=0
        )
        
        if page == "🏠 Home":
            st.session_state.docker_page = 'home'
        elif page == "📦 Container Management":
            st.session_state.docker_page = 'containers'
        elif page == "🔄 Docker Compose":
            st.session_state.docker_page = 'compose'
        elif page == "📄 Dockerfile Generator":
            st.session_state.docker_page = 'dockerfile'
        elif page == "🤖 AI Assistant":
            st.session_state.docker_page = 'ai'
        elif page == "📊 System Info":
            st.session_state.docker_page = 'system'
        elif page == "⚙️ Advanced Tasks":
            st.session_state.docker_page = 'advanced'

    # Page routing
    if st.session_state.docker_page == 'home':
        show_home_page()
    elif st.session_state.docker_page == 'containers':
        show_container_management()
    elif st.session_state.docker_page == 'compose':
        show_docker_compose()
    elif st.session_state.docker_page == 'dockerfile':
        show_dockerfile_generator()
    elif st.session_state.docker_page == 'ai':
        show_ai_assistant()
    elif st.session_state.docker_page == 'system':
        show_system_info()
    elif st.session_state.docker_page == 'advanced':
        show_docker_advanced()

def show_home_page():
    """Show the home page with overview"""
    st.header("🏠 Welcome to DOX")
    st.markdown("""
    **DOX** is your comprehensive Docker automation tool with the following features:
    
    - 📦 **Container Management**: Create, start, stop, and manage containers
    - 🔄 **Docker Compose**: Generate and manage multi-container applications
    - 📄 **Dockerfile Generator**: Create Dockerfiles with AI assistance
    - 🤖 **AI Assistant**: Natural language to Docker commands
    - 📊 **System Info**: Monitor Docker system resources
    """)

def show_container_management():
    """Show container management page"""
    st.header("📦 Container Management")
    
    # Container operations
    st.subheader("🔧 Container Operations")
    
        col1, col2 = st.columns(2)
        
        with col1:
        st.markdown("### 🚀 Create & Run Container")
        image_name = st.text_input("Image Name:", placeholder="nginx:latest")
        container_name = st.text_input("Container Name (optional):", placeholder="my-nginx")
        port_mapping = st.text_input("Port Mapping (optional):", placeholder="80:80")
        
        if st.button("🐳 Run Container"):
            if image_name:
                command = f"docker run -d"
                if container_name:
                    command += f" --name {container_name}"
                if port_mapping:
                    command += f" -p {port_mapping}"
                command += f" {image_name}"
                
                success, output = run_docker_command(command)
                        if success:
                    st.success("✅ Container started successfully!")
                else:
                    st.error(f"❌ Error: {output}")
            else:
                st.warning("⚠️ Please enter an image name")
            
            with col2:
        st.markdown("### 🛑 Container Control")
        containers = get_containers()
        if containers:
            container_names = [c.get('Names', 'Unknown') for c in containers]
            selected_container = st.selectbox("Select Container:", container_names)
            
            col_a, col_b, col_c = st.columns(3)
            
            with col_a:
                if st.button("▶️ Start"):
                    success, output = run_docker_command(f"docker start {selected_container}")
                    if success:
                        st.success("✅ Container started!")
                    else:
                        st.error(f"❌ Error: {output}")
            
            with col_b:
                if st.button("⏹️ Stop"):
                    success, output = run_docker_command(f"docker stop {selected_container}")
                    if success:
                        st.success("✅ Container stopped!")
                    else:
                        st.error(f"❌ Error: {output}")
            
            with col_c:
                if st.button("🗑️ Remove"):
                    success, output = run_docker_command(f"docker rm {selected_container}")
                    if success:
                        st.success("✅ Container removed!")
                    else:
                        st.error(f"❌ Error: {output}")
        else:
            st.info("No containers found")
    
    # Container list
    st.subheader("📋 Container List")
    containers = get_containers()
    if containers:
        df = pd.DataFrame(containers)
        st.dataframe(df[['Names', 'Image', 'Status', 'Ports']] if 'Names' in df.columns else df)
                    else:
        st.info("No containers found")

def show_docker_compose():
    """Show Docker Compose page"""
    st.header("🔄 Docker Compose")
    
    st.markdown("### 📝 Docker Compose Generator")
    
    # Service configuration
    service_name = st.text_input("Service Name:", placeholder="web")
    image = st.text_input("Image:", placeholder="nginx:latest")
    ports = st.text_input("Ports (optional):", placeholder="80:80")
    environment = st.text_area("Environment Variables (optional):", placeholder="NODE_ENV=production")
    volumes = st.text_area("Volumes (optional):", placeholder="./app:/app")
    
    if st.button("📄 Generate Docker Compose"):
        compose_content = f"""version: '3.8'

services:
  {service_name}:
    image: {image}
    ports:
      - "{ports}"
    environment:
      - {environment}
    volumes:
      - {volumes}
"""
        st.code(compose_content, language='yaml')
        
        # Download button
        st.download_button(
            label="💾 Download docker-compose.yml",
            data=compose_content,
            file_name="docker-compose.yml",
            mime="text/yaml"
        )

def show_dockerfile_generator():
    """Show Dockerfile generator page"""
    st.header("📄 Dockerfile Generator")
    
    st.markdown("### 🤖 AI-Powered Dockerfile Generation")
    
            app_description = st.text_area(
                "Describe your application:",
        placeholder="A Python Flask web application with Redis cache and PostgreSQL database...",
        height=100
            )
            
            if st.button("🤖 Generate Dockerfile"):
                if app_description:
            # Simple template-based generation
            if "python" in app_description.lower() or "flask" in app_description.lower():
                dockerfile_content = """# Use the official Python runtime as a parent image
FROM python:3.9-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \\
    gcc \\
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copy project
COPY . /app/

# Expose port
EXPOSE 5000

# Run the application
CMD ["python", "app.py"]"""
                        else:
                dockerfile_content = """# Use a base image
FROM ubuntu:20.04

# Set environment variables
ENV DEBIAN_FRONTEND=noninteractive

# Update package list and install dependencies
RUN apt-get update && apt-get install -y \\
    curl \\
    wget \\
    && rm -rf /var/lib/apt/lists/*

# Set work directory
WORKDIR /app

# Copy application files
COPY . /app/

# Expose port
EXPOSE 8080

# Run the application
CMD ["echo", "Please customize this Dockerfile for your application"]"""
            
            st.code(dockerfile_content, language='dockerfile')
                        
                        # Download button
                        st.download_button(
                            label="💾 Download Dockerfile",
                            data=dockerfile_content,
                            file_name="Dockerfile",
                mime="text/plain"
            )
        else:
            st.warning("⚠️ Please describe your application")

def show_ai_assistant():
    """Show AI assistant page"""
    st.header("🤖 AI Assistant")
    
    st.markdown("### 🧠 Natural Language to Docker Commands")
    
    user_request = st.text_area(
        "Describe your Docker task:",
        placeholder="Start a nginx container on port 80, or list all running containers...",
        height=100
    )
    
    if st.button("🤖 Generate Command"):
        if user_request:
            # Simple pattern matching
            request_lower = user_request.lower()
            
            if "list" in request_lower and "container" in request_lower:
                command = "docker ps -a"
            elif "start" in request_lower and "container" in request_lower:
                command = "docker start"
            elif "stop" in request_lower and "container" in request_lower:
                command = "docker stop"
            elif "remove" in request_lower and "container" in request_lower:
                command = "docker rm"
            elif "list" in request_lower and "image" in request_lower:
                command = "docker images"
            elif "build" in request_lower and "image" in request_lower:
                command = "docker build -t"
                            else:
                command = "docker ps"
            
            st.code(command, language='bash')
            
            # Execute command option
            if st.button("▶️ Execute Command"):
                success, output = run_docker_command(command)
                if success:
                    st.success("✅ Command executed successfully!")
                    st.text(output)
                else:
                    st.error(f"❌ Error: {output}")
        else:
            st.warning("⚠️ Please describe your Docker task")

def show_system_info():
    """Show system information page"""
    st.header("📊 Docker System Information")
    
    # Docker info
    st.subheader("🐳 Docker Info")
    success, output = run_docker_command("docker info")
    if success:
        st.text(output)
    else:
        st.error(f"❌ Error: {output}")
    
    # System stats
    col1, col2 = st.columns(2)
    
                with col1:
        st.subheader("📦 Images")
        images = get_images()
        if images:
            df = pd.DataFrame(images)
            st.dataframe(df[['Repository', 'Tag', 'Size']] if 'Repository' in df.columns else df)
        else:
            st.info("No images found")
    
                with col2:
        st.subheader("🌐 Networks")
        try:
            result = subprocess.run(['docker', 'network', 'ls', '--format', '{{.Name}}'], 
                                  capture_output=True, text=True)
            networks = result.stdout.strip().split('\n')
            if networks:
                st.write(networks)
            else:
                st.info("No networks found")
        except:
            st.info("No networks found")
