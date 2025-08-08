import streamlit as st
from PIL import Image
import time
import sys
import traceback
import importlib
import json
from datetime import datetime

# ================= Page Configuration =================
st.set_page_config(
    page_title="Unified DevOps + AI Dashboard",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================= Module Loading System =================
def safe_import_module(module_name, module_path):
    """Safely import a module and return the module object"""
    try:
        module = importlib.import_module(module_path)
        return module
    except Exception as e:
        st.sidebar.error(f"⚠️ Failed to load {module_name}: {str(e)}")
        return None

# Define module mappings with enhanced metadata
MODULE_MAPPINGS = {
    "awsautomate": {
        "path": "modules.awsautomate",
        "icon": "☁️",
        "title": "AWS Automation",
        "description": "Cloud infrastructure automation and management",
        "category": "Cloud"
    },
    "dockermenu": {
        "path": "modules.dockermenu",
        "icon": "🐳",
        "title": "Docker Management",
        "description": "Container orchestration and deployment",
        "category": "DevOps"
    },
    "GENAI": {
        "path": "modules.GENAI",
        "icon": "🤖",
        "title": "Generative AI",
        "description": "Advanced AI models and text generation",
        "category": "AI"
    },
    "github_automation": {
        "path": "modules.github_automation",
        "icon": "📚",
        "title": "GitHub Automation",
        "description": "Repository management and CI/CD",
        "category": "DevOps"
    },
    "iac": {
        "path": "modules.iac",
        "icon": "🏗️",
        "title": "Infrastructure as Code",
        "description": "Terraform and cloud provisioning",
        "category": "Cloud"
    },
    "kubernetesmenue": {
        "path": "modules.kubernetesmenue",
        "icon": "⚙️",
        "title": "Kubernetes",
        "description": "Container orchestration platform",
        "category": "DevOps"
    },
    "linux": {
        "path": "modules.linux",
        "icon": "🐧",
        "title": "Linux Tools",
        "description": "System administration utilities",
        "category": "System"
    },
    "ml_dashboard": {
        "path": "modules.ml_dashboard",
        "icon": "📊",
        "title": "ML Dashboard",
        "description": "Machine learning analytics",
        "category": "AI"
    },
    "ml_regress": {
        "path": "modules.ml_regress",
        "icon": "📈",
        "title": "ML Regression",
        "description": "Regression analysis tools",
        "category": "AI"
    },
    "promptengineeing": {
        "path": "modules.promptengineeing",
        "icon": "💬",
        "title": "Prompt Engineering",
        "description": "AI prompt optimization",
        "category": "AI"
    },
    "pythonmenu": {
        "path": "modules.pythonmenu",
        "icon": "🐍",
        "title": "Python Tools",
        "description": "Python development utilities",
        "category": "Development"
    },
    "testingagent": {
        "path": "modules.testingagent",
        "icon": "🧪",
        "title": "Testing Agent",
        "description": "Automated testing framework",
        "category": "Development"
    },
    "webdev": {
        "path": "modules.webdev",
        "icon": "🌐",
        "title": "Web Development",
        "description": "Frontend and backend tools",
        "category": "Development"
    },
    "projects": {
        "path": "modules.projects",
        "icon": "��",
        "title": "Project Management",
        "description": "Project tracking and organization",
        "category": "Management"
    }
}

# Load all modules
loaded_modules = {}
for module_name, module_info in MODULE_MAPPINGS.items():
    module = safe_import_module(module_name, module_info["path"])
    if module:
        loaded_modules[module_name] = module

# ================= Ultra Modern CSS Design =================
st.markdown("""
<style>
    /* Modern CSS Variables */
    :root {
        --primary-color: #6366f1;
        --primary-dark: #4f46e5;
        --secondary-color: #8b5cf6;
        --accent-color: #06b6d4;
        --success-color: #10b981;
        --warning-color: #f59e0b;
        --danger-color: #ef4444;
        --dark-bg: #0f172a;
        --darker-bg: #020617;
        --card-bg: rgba(30, 41, 59, 0.8);
        --card-hover: rgba(51, 65, 85, 0.9);
        --text-primary: #f8fafc;
        --text-secondary: #cbd5e1;
        --text-muted: #64748b;
        --border-color: rgba(148, 163, 184, 0.2);
        --border-radius: 16px;
        --border-radius-lg: 24px;
        --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
        --shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        --shadow-lg: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
        --shadow-xl: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
        --gradient-primary: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        --gradient-secondary: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        --gradient-success: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        --gradient-warning: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
        --gradient-danger: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        --transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        --transition-fast: all 0.15s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    /* Global Styles */
    .main {
        background: var(--dark-bg);
        color: var(--text-primary);
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: var(--darker-bg);
    }
    
    ::-webkit-scrollbar-thumb {
        background: var(--border-color);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: var(--text-muted);
    }
    
    /* Enhanced Sidebar */
    .css-1d391kg {
        background: var(--darker-bg);
        border-right: 1px solid var(--border-color);
    }
    
    /* Navigation Menu */
    .nav-menu {
        display: flex;
        flex-direction: column;
        gap: 0.5rem;
        padding: 1rem 0;
    }
    
    .nav-item {
        display: flex;
        align-items: center;
        padding: 0.75rem 1rem;
        border-radius: var(--border-radius);
        color: var(--text-secondary);
        text-decoration: none;
        transition: var(--transition);
        margin-bottom: 0.25rem;
        font-weight: 500;
    }
    
    .nav-item:hover {
        background: var(--card-bg);
        color: var(--text-primary);
        transform: translateX(4px);
    }
    
    .nav-item.active {
        background: var(--gradient-primary);
        color: white;
        box-shadow: var(--shadow);
    }
    
    .nav-icon {
        margin-right: 0.75rem;
        font-size: 1.2rem;
    }
    
    /* Hero Section */
    .hero-container {
        background: var(--gradient-primary);
        padding: 4rem 2rem;
        border-radius: var(--border-radius-lg);
        margin-bottom: 3rem;
        text-align: center;
        box-shadow: var(--shadow-xl);
        position: relative;
        overflow: hidden;
    }
    
    .hero-container::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="grain" width="100" height="100" patternUnits="userSpaceOnUse"><circle cx="50" cy="50" r="1" fill="white" opacity="0.1"/></pattern></defs><rect width="100" height="100" fill="url(%23grain)"/></svg>');
        opacity: 0.3;
    }
    
    .hero-title {
        font-size: 3.5rem;
        font-weight: 900;
        margin-bottom: 1rem;
        text-shadow: 0 4px 8px rgba(0,0,0,0.3);
        position: relative;
        z-index: 1;
        background: linear-gradient(45deg, #ffffff, #f1f5f9);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .hero-subtitle {
        font-size: 1.5rem;
        margin-bottom: 2rem;
        opacity: 0.95;
        position: relative;
        z-index: 1;
        font-weight: 300;
    }
    
    .hero-description {
        font-size: 1.2rem;
        max-width: 800px;
        margin: 0 auto 2rem;
        line-height: 1.8;
        position: relative;
        z-index: 1;
        opacity: 0.9;
    }
    
    /* Stats Grid */
    .stats-container {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1.5rem;
        margin: 3rem 0;
    }
    
    .stat-card {
        background: var(--card-bg);
        backdrop-filter: blur(20px);
        border-radius: var(--border-radius);
        padding: 2rem;
        text-align: center;
        border: 1px solid var(--border-color);
        transition: var(--transition);
        position: relative;
        overflow: hidden;
    }
    
    .stat-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: var(--gradient-primary);
    }
    
    .stat-card:hover {
        transform: translateY(-4px);
        box-shadow: var(--shadow-lg);
        border-color: var(--primary-color);
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: 900;
        color: var(--primary-color);
        margin-bottom: 0.5rem;
    }
    
    .stat-label {
        color: var(--text-secondary);
        font-weight: 500;
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    /* Feature Cards */
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
        gap: 2rem;
        margin: 3rem 0;
    }
    
    .feature-card {
        background: var(--card-bg);
        backdrop-filter: blur(20px);
        border-radius: var(--border-radius);
        padding: 2.5rem;
        box-shadow: var(--shadow);
        border: 1px solid var(--border-color);
        transition: var(--transition);
        position: relative;
        overflow: hidden;
        cursor: pointer;
    }
    
    .feature-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: var(--gradient-primary);
    }
    
    .feature-card:hover {
        transform: translateY(-8px);
        box-shadow: var(--shadow-xl);
        border-color: var(--primary-color);
        background: var(--card-hover);
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1.5rem;
        display: block;
        filter: drop-shadow(0 4px 8px rgba(0,0,0,0.3));
    }
    
    .feature-title {
        font-size: 1.5rem;
        font-weight: 700;
        margin-bottom: 1rem;
        color: var(--text-primary);
    }
    
    .feature-description {
        color: var(--text-secondary);
        line-height: 1.6;
        font-size: 0.95rem;
    }
    
    /* Module Grid */
    .module-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
        gap: 1.5rem;
        margin: 2rem 0;
    }
    
    .module-card {
        background: var(--card-bg);
        backdrop-filter: blur(20px);
        border-radius: var(--border-radius);
        padding: 2rem;
        border: 1px solid var(--border-color);
        transition: var(--transition);
        cursor: pointer;
        position: relative;
        overflow: hidden;
    }
    
    .module-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: var(--gradient-primary);
    }
    
    .module-card:hover {
        transform: translateY(-4px);
        box-shadow: var(--shadow-lg);
        border-color: var(--primary-color);
        background: var(--card-hover);
    }
    
    .module-header {
        display: flex;
        align-items: center;
        margin-bottom: 1rem;
    }
    
    .module-icon {
        font-size: 2rem;
        margin-right: 1rem;
        filter: drop-shadow(0 2px 4px rgba(0,0,0,0.3));
    }
    
    .module-title {
        font-size: 1.25rem;
        font-weight: 600;
        color: var(--text-primary);
        margin: 0;
    }
    
    .module-description {
        color: var(--text-secondary);
        font-size: 0.9rem;
        line-height: 1.5;
        margin-bottom: 1rem;
    }
    
    .module-category {
        display: inline-block;
        background: var(--gradient-primary);
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    /* Animations */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes pulse {
        0%, 100% {
            transform: scale(1);
        }
        50% {
            transform: scale(1.05);
        }
    }
    
    .animate-fade-in {
        animation: fadeInUp 0.6s ease-out;
    }
    
    .animate-pulse {
        animation: pulse 2s infinite;
    }
    
    /* Loading Spinner */
    .loading-spinner {
        display: inline-block;
        width: 20px;
        height: 20px;
        border: 3px solid var(--border-color);
        border-radius: 50%;
        border-top-color: var(--primary-color);
        animation: spin 1s ease-in-out infinite;
    }
    
    @keyframes spin {
        to { transform: rotate(360deg); }
    }
    
    /* Status Indicators */
    .status-indicator {
        display: inline-block;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        margin-right: 0.5rem;
    }
    
    .status-online {
        background: var(--success-color);
        box-shadow: 0 0 8px var(--success-color);
    }
    
    .status-offline {
        background: var(--danger-color);
        box-shadow: 0 0 8px var(--danger-color);
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .hero-title {
            font-size: 2.5rem;
        }
        
        .feature-grid {
            grid-template-columns: 1fr;
        }
        
        .module-grid {
            grid-template-columns: 1fr;
        }
    }
</style>
""", unsafe_allow_html=True)

# ================= Session State Management =================
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'home'

if 'selected_module' not in st.session_state:
    st.session_state.selected_module = None

# ================= Enhanced Navigation =================
def create_sidebar():
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center; padding: 2rem 0;">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">🚀</div>
            <div style="font-size: 1.2rem; font-weight: 600; color: var(--text-primary);">DevOps AI</div>
            <div style="font-size: 0.8rem; color: var(--text-muted);">Unified Dashboard</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Navigation menu
        st.markdown("### Navigation")
        
        # Home button
        if st.button("🏠 Home", key="nav_home", use_container_width=True):
            st.session_state.current_page = 'home'
            st.rerun()
        
        # Modules by category
        categories = {}
        for module_name, module_info in MODULE_MAPPINGS.items():
            category = module_info['category']
            if category not in categories:
                categories[category] = []
            categories[category].append((module_name, module_info))
        
        for category, modules in categories.items():
            st.markdown(f"**{category}**")
            for module_name, module_info in modules:
                if st.button(
                    f"{module_info['icon']} {module_info['title']}", 
                    key=f"nav_{module_name}",
                    use_container_width=True
                ):
                    st.session_state.current_page = 'module'
                    st.session_state.selected_module = module_name
                    st.rerun()
            st.markdown("---")
        
        # System status
        st.markdown("### System Status")
        loaded_count = len(loaded_modules)
        total_count = len(MODULE_MAPPINGS)
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Modules", loaded_count, f"/{total_count}")
        with col2:
            percentage = (loaded_count / total_count) * 100 if total_count > 0 else 0
            st.metric("Success", f"{percentage:.0f}%")

# ================= Enhanced Home Page =================
def show_home():
    st.markdown("""
    <div class="hero-container animate-fade-in">
        <div class="hero-title">🚀 Unified DevOps + AI Dashboard</div>
        <div class="hero-subtitle">The Ultimate Productivity Suite for Modern Development</div>
        <div class="hero-description">
            Experience the future of integrated development with our comprehensive platform that seamlessly 
            combines Machine Learning, DevOps automation, and AI tools in one powerful interface. 
            Streamline your workflow from development to deployment with cutting-edge technologies.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Statistics overview
    st.markdown("""
    <div class="stats-container">
        <div class="stat-card">
            <div class="stat-number">15+</div>
            <div class="stat-label">Integrated Modules</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">100%</div>
            <div class="stat-label">Python Powered</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">24/7</div>
            <div class="stat-label">Availability</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">∞</div>
            <div class="stat-label">Possibilities</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Module showcase
    st.markdown("## 🎯 Available Modules")
    
    # Group modules by category
    categories = {}
    for module_name, module_info in MODULE_MAPPINGS.items():
        category = module_info['category']
        if category not in categories:
            categories[category] = []
        categories[category].append((module_name, module_info))
    
    for category, modules in categories.items():
        st.markdown(f"### {category}")
        
        cols = st.columns(min(len(modules), 3))
        for i, (module_name, module_info) in enumerate(modules):
            with cols[i % 3]:
                if st.button(
                    f"{module_info['icon']} {module_info['title']}",
                    key=f"home_{module_name}",
                    use_container_width=True
                ):
                    st.session_state.current_page = 'module'
                    st.session_state.selected_module = module_name
                    st.rerun()
        
        st.markdown("---")

# ================= Module Execution =================
def run_module_safely(module_name):
    """Safely run a module with error handling"""
    if module_name in loaded_modules:
        try:
            module = loaded_modules[module_name]
            if hasattr(module, 'run'):
                module.run()
            else:
                st.error(f"Module {module_name} doesn't have a run function")
        except Exception as e:
            st.error(f"Error running module {module_name}: {str(e)}")
            st.code(traceback.format_exc())
    else:
        st.error(f"Module {module_name} not found")

# ================= Main Application =================
def main():
    create_sidebar()
    
    if st.session_state.current_page == 'home':
        show_home()
    elif st.session_state.current_page == 'module' and st.session_state.selected_module:
        module_name = st.session_state.selected_module
        module_info = MODULE_MAPPINGS[module_name]
        
        # Module header
        st.markdown(f"""
        <div style="display: flex; align-items: center; margin-bottom: 2rem;">
            <div style="font-size: 3rem; margin-right: 1rem;">{module_info['icon']}</div>
            <div>
                <h1 style="margin: 0; color: var(--text-primary);">{module_info['title']}</h1>
                <p style="margin: 0; color: var(--text-secondary);">{module_info['description']}</p>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Run the module
        run_module_safely(module_name)

if __name__ == "__main__":
    main()
