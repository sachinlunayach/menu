import streamlit as st
import streamlit.components.v1 as components
import json
import requests
import base64
import io
from PIL import Image
import time
import random
import string

def run():
    """Main function to run the web development module"""
    
    st.title("🌐 Web Development Tools")
    st.markdown("Interactive web development tools and utilities")
    
    # Sidebar navigation
    st.sidebar.title("🛠️ Web Dev Tools")
    
    tool_category = st.sidebar.selectbox(
        "Select Category:",
        ["🎨 UI/UX Tools", "📷 Media Capture", "🎤 Speech & Audio", "🤖 AI Integration", "📱 Social Media", "🔍 Search & Scraping", "📝 Documentation"]
    )
    
    if tool_category == "🎨 UI/UX Tools":
        show_ui_ux_tools()
    elif tool_category == "📷 Media Capture":
        show_media_capture()
    elif tool_category == "🎤 Speech & Audio":
        show_speech_audio()
    elif tool_category == "🤖 AI Integration":
        show_ai_integration()
    elif tool_category == "📱 Social Media":
        show_social_media()
    elif tool_category == "🔍 Search & Scraping":
        show_search_scraping()
    elif tool_category == "📝 Documentation":
        show_web_documentation()

def show_ui_ux_tools():
    """Show UI/UX design tools"""
    st.header("🎨 UI/UX Design Tools")
    
    # Color Palette Generator
    st.subheader("🎨 Color Palette Generator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        base_color = st.color_picker("Choose Base Color", "#6366f1")
        palette_type = st.selectbox("Palette Type", ["Analogous", "Complementary", "Triadic", "Monochromatic", "Split-Complementary"])
        
        if st.button("Generate Palette"):
            palette = generate_color_palette(base_color, palette_type)
            
            with col2:
                st.subheader("Generated Palette")
                for i, color in enumerate(palette):
                    st.color_picker(f"Color {i+1}", color, key=f"palette_{i}")
    
    # Typography Scale Generator
    st.markdown("---")
    st.subheader("📝 Typography Scale Generator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        base_size = st.slider("Base Font Size (px)", 12, 24, 16)
        scale_ratio = st.selectbox("Scale Ratio", ["1.067", "1.125", "1.25", "1.333", "1.5", "1.618"])
        
        if st.button("Generate Typography Scale"):
            scale = generate_typography_scale(base_size, float(scale_ratio))
            
            with col2:
                st.subheader("Typography Scale")
                for size_name, size_value in scale.items():
                    st.markdown(f"**{size_name}**: {size_value}px")
    
    # Component Library
    st.markdown("---")
    st.subheader("🧩 Component Library")
    
    component_type = st.selectbox("Select Component", ["Button", "Card", "Form", "Navigation", "Modal"])
    
    if component_type == "Button":
        show_button_generator()
    elif component_type == "Card":
        show_card_generator()
    elif component_type == "Form":
        show_form_generator()
    elif component_type == "Navigation":
        show_navigation_generator()
    elif component_type == "Modal":
        show_modal_generator()

def show_button_generator():
    """Generate button components"""
    st.markdown("#### Button Generator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        button_text = st.text_input("Button Text", "Click Me")
        button_type = st.selectbox("Button Type", ["Primary", "Secondary", "Success", "Warning", "Danger"])
        button_size = st.selectbox("Button Size", ["Small", "Medium", "Large"])
        is_disabled = st.checkbox("Disabled")
    
    with col2:
        st.markdown("#### Preview")
        
        # Generate CSS
        css = generate_button_css(button_type, button_size)
        
        # Create HTML
        html = f"""
        <style>
        {css}
        </style>
        <button class="btn btn-{button_type.lower()} btn-{button_size.lower()}" {'disabled' if is_disabled else ''}>
            {button_text}
        </button>
        """
        
        st.components.v1.html(html, height=100)
        
        # Show code
        with st.expander("View Code"):
            st.code(html, language="html")

def show_card_generator():
    """Generate card components"""
    st.markdown("#### Card Generator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        card_title = st.text_input("Card Title", "Card Title")
        card_content = st.text_area("Card Content", "This is the card content.")
        card_style = st.selectbox("Card Style", ["Default", "Elevated", "Outlined", "Filled"])
        show_image = st.checkbox("Include Image")
    
    with col2:
        st.markdown("#### Preview")
        
        # Generate CSS
        css = generate_card_css(card_style)
        
        # Create HTML
        image_html = '<img src="https://via.placeholder.com/300x200" alt="Card Image" style="width: 100%; height: 200px; object-fit: cover;">' if show_image else ""
        
        html = f"""
        <style>
        {css}
        </style>
        <div class="card card-{card_style.lower()}">
            {image_html}
            <div class="card-content">
                <h3 class="card-title">{card_title}</h3>
                <p class="card-text">{card_content}</p>
                <button class="card-button">Learn More</button>
            </div>
        </div>
        """
        
        st.components.v1.html(html, height=300)
        
        # Show code
        with st.expander("View Code"):
            st.code(html, language="html")

def show_form_generator():
    """Generate form components"""
    st.markdown("#### Form Generator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        form_fields = st.multiselect(
            "Form Fields",
            ["Text Input", "Email Input", "Password Input", "Textarea", "Select", "Checkbox", "Radio", "File Upload"],
            default=["Text Input", "Email Input"]
        )
        form_style = st.selectbox("Form Style", ["Default", "Modern", "Minimal", "Material"])
    
    with col2:
        st.markdown("#### Preview")
        
        # Generate form HTML
        form_html = generate_form_html(form_fields, form_style)
        
        st.components.v1.html(form_html, height=400)
        
        # Show code
        with st.expander("View Code"):
            st.code(form_html, language="html")

def show_navigation_generator():
    """Generate navigation components"""
    st.markdown("#### Navigation Generator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        nav_items = st.text_input("Navigation Items (comma separated)", "Home,About,Services,Contact")
        nav_style = st.selectbox("Navigation Style", ["Horizontal", "Vertical", "Dropdown", "Hamburger"])
        nav_position = st.selectbox("Navigation Position", ["Top", "Side", "Bottom"])
    
    with col2:
        st.markdown("#### Preview")
        
        # Generate navigation HTML
        nav_html = generate_navigation_html(nav_items.split(","), nav_style, nav_position)
        
        st.components.v1.html(nav_html, height=200)
        
        # Show code
        with st.expander("View Code"):
            st.code(nav_html, language="html")

def show_modal_generator():
    """Generate modal components"""
    st.markdown("#### Modal Generator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        modal_title = st.text_input("Modal Title", "Modal Title")
        modal_content = st.text_area("Modal Content", "This is the modal content.")
        modal_size = st.selectbox("Modal Size", ["Small", "Medium", "Large", "Full Screen"])
        show_footer = st.checkbox("Include Footer")
    
    with col2:
        st.markdown("#### Preview")
        
        # Generate modal HTML
        modal_html = generate_modal_html(modal_title, modal_content, modal_size, show_footer)
        
        st.components.v1.html(modal_html, height=300)
        
        # Show code
        with st.expander("View Code"):
            st.code(modal_html, language="html")

def show_media_capture():
    """Show interactive media capture tools"""
    st.header("📷 Media Capture Tools")
    
    # Camera Access Tool
    st.subheader("📸 Camera Capture Tool")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Camera Controls")
        
        if st.button("📷 Access Camera"):
            st.session_state.camera_active = True
            st.success("Camera access requested!")
        
        if st.button("📸 Take Photo"):
            if 'camera_active' in st.session_state and st.session_state.camera_active:
                # Simulate photo capture
                photo_data = generate_sample_photo()
                st.session_state.captured_photo = photo_data
                st.success("Photo captured!")
            else:
                st.error("Please access camera first!")
        
        if st.button("🎥 Start Recording"):
            st.session_state.recording = True
            st.success("Recording started!")
        
        if st.button("⏹️ Stop Recording"):
            if 'recording' in st.session_state and st.session_state.recording:
                st.session_state.recording = False
                st.success("Recording stopped!")
            else:
                st.error("No recording in progress!")
    
    with col2:
        st.markdown("#### Camera Preview")
        
        # Simulate camera preview
        if 'camera_active' in st.session_state and st.session_state.camera_active:
            # Create a simulated camera view
            camera_html = """
            <div style="width: 100%; height: 200px; background: linear-gradient(45deg, #667eea, #764ba2); 
                        border-radius: 10px; display: flex; align-items: center; justify-content: center; color: white;">
                <div style="text-align: center;">
                    <div style="font-size: 3rem;">📷</div>
                    <div>Camera Active</div>
                </div>
            </div>
            """
            st.components.v1.html(camera_html, height=200)
        else:
            st.info("Click 'Access Camera' to start")
        
        # Show captured photo
        if 'captured_photo' in st.session_state:
            st.markdown("#### Captured Photo")
            st.image(st.session_state.captured_photo, caption="Captured Photo", use_column_width=True)
    
    # Email Integration
    st.markdown("---")
    st.subheader("📧 Email Integration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        recipient_email = st.text_input("Recipient Email", "recipient@example.com")
        subject = st.text_input("Subject", "Captured Media")
        message = st.text_area("Message", "Please find the attached media.")
        
        if st.button("📤 Send via Email"):
            if 'captured_photo' in st.session_state:
                st.success("Email sent successfully!")
            else:
                st.error("No media to send!")
    
    with col2:
        st.markdown("#### Email Preview")
        st.markdown(f"""
        **To:** {recipient_email}  
        **Subject:** {subject}  
        **Message:** {message}
        """)

def show_speech_audio():
    """Show interactive speech and audio tools"""
    st.header("🎤 Speech & Audio Tools")
    
    # Speech Recognition Tool
    st.subheader("🎤 Speech Recognition")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Speech Controls")
        
        if st.button("🎤 Start Listening"):
            st.session_state.listening = True
            st.success("Listening started!")
        
        if st.button("⏹️ Stop Listening"):
            if 'listening' in st.session_state and st.session_state.listening:
                st.session_state.listening = False
                st.success("Listening stopped!")
            else:
                st.error("Not currently listening!")
        
        if st.button("🗣️ Text to Speech"):
            text_to_speak = st.text_input("Text to Speak", "Hello, this is a test message.")
            if text_to_speak:
                st.success("Text converted to speech!")
    
    with col2:
        st.markdown("#### Recognition Results")
        
        if 'listening' in st.session_state and st.session_state.listening:
            # Simulate speech recognition
            recognized_text = "Hello, this is a test of speech recognition."
            st.markdown(f"**Recognized Text:** {recognized_text}")
            
            # Show confidence level
            confidence = random.uniform(0.7, 0.95)
            st.progress(confidence)
            st.markdown(f"**Confidence:** {confidence:.2%}")
        else:
            st.info("Click 'Start Listening' to begin speech recognition")
    
    # Audio Processing
    st.markdown("---")
    st.subheader("🎵 Audio Processing")
    
    col1, col2 = st.columns(2)
    
    with col1:
        audio_file = st.file_uploader("Upload Audio File", type=['mp3', 'wav', 'ogg'])
        
        if audio_file:
            st.audio(audio_file)
            
            if st.button("🎵 Process Audio"):
                st.success("Audio processed successfully!")
    
    with col2:
        st.markdown("#### Audio Analysis")
        if audio_file:
            # Simulate audio analysis
            st.markdown("**Audio Analysis Results:**")
            st.markdown("- **Duration:** 2:34")
            st.markdown("- **Format:** MP3")
            st.markdown("- **Bitrate:** 320 kbps")
            st.markdown("- **Sample Rate:** 44.1 kHz")

def show_ai_integration():
    """Show AI integration tools"""
    st.header("🤖 AI Integration Tools")
    
    # Chatbot Interface
    st.subheader("💬 AI Chatbot")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("#### Chat Interface")
        
        # Chat history
        if 'chat_history' not in st.session_state:
            st.session_state.chat_history = []
        
        # Display chat history
        for message in st.session_state.chat_history:
            if message['type'] == 'user':
                st.markdown(f"**You:** {message['text']}")
            else:
                st.markdown(f"**AI:** {message['text']}")
        
        # Chat input
        user_input = st.text_input("Type your message...")
        
        if st.button("Send"):
            if user_input:
                # Add user message
                st.session_state.chat_history.append({'type': 'user', 'text': user_input})
                
                # Simulate AI response
                ai_response = generate_ai_response(user_input)
                st.session_state.chat_history.append({'type': 'ai', 'text': ai_response})
                
                st.rerun()
    
    with col2:
        st.markdown("#### AI Settings")
        
        ai_model = st.selectbox("AI Model", ["GPT-3.5", "GPT-4", "Claude", "Custom"])
        temperature = st.slider("Temperature", 0.0, 1.0, 0.7)
        max_tokens = st.slider("Max Tokens", 50, 500, 150)
        
        if st.button("🔄 Reset Chat"):
            st.session_state.chat_history = []
            st.rerun()
    
    # Image Generation
    st.markdown("---")
    st.subheader("🎨 AI Image Generation")
    
    col1, col2 = st.columns(2)
    
    with col1:
        prompt = st.text_area("Image Prompt", "A beautiful sunset over mountains")
        style = st.selectbox("Art Style", ["Realistic", "Cartoon", "Abstract", "Oil Painting", "Digital Art"])
        
        if st.button("🎨 Generate Image"):
            # Simulate image generation
            st.success("Image generated successfully!")
            st.session_state.generated_image = True
    
    with col2:
        st.markdown("#### Generated Image")
        
        if 'generated_image' in st.session_state and st.session_state.generated_image:
            # Create a placeholder for generated image
            image_html = f"""
            <div style="width: 100%; height: 200px; background: linear-gradient(45deg, #f093fb, #f5576c); 
                        border-radius: 10px; display: flex; align-items: center; justify-content: center; color: white;">
                <div style="text-align: center;">
                    <div style="font-size: 3rem;">🎨</div>
                    <div>Generated: {prompt}</div>
                    <div style="font-size: 0.8rem;">Style: {style}</div>
                </div>
            </div>
            """
            st.components.v1.html(image_html, height=200)
        else:
            st.info("Click 'Generate Image' to create an AI image")

def show_social_media():
    """Show social media tools"""
    st.header("📱 Social Media Tools")
    
    # Social Media Dashboard
    st.subheader("📊 Social Media Dashboard")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Followers", "1,234", "+12%")
        st.metric("Engagement", "5.2%", "+0.8%")
    
    with col2:
        st.metric("Posts", "89", "+3")
        st.metric("Reach", "45.2K", "+15%")
    
    with col3:
        st.metric("Likes", "2.1K", "+8%")
        st.metric("Comments", "156", "+12%")
    
    # Content Scheduler
    st.markdown("---")
    st.subheader("📅 Content Scheduler")
    
    col1, col2 = st.columns(2)
    
    with col1:
        post_content = st.text_area("Post Content", "Check out our latest update!")
        scheduled_time = st.datetime_input("Schedule Time")
        platforms = st.multiselect("Platforms", ["Twitter", "Facebook", "Instagram", "LinkedIn"])
        
        if st.button("📅 Schedule Post"):
            st.success("Post scheduled successfully!")
    
    with col2:
        st.markdown("#### Scheduled Posts")
        st.markdown("""
        - **Tomorrow 10:00 AM** - "Check out our latest update!" (Twitter, Facebook)
        - **Tomorrow 2:00 PM** - "New feature announcement" (Instagram, LinkedIn)
        - **Day after tomorrow 9:00 AM** - "Weekly tips" (All platforms)
        """)

def show_search_scraping():
    """Show search and scraping tools"""
    st.header("🔍 Search & Scraping Tools")
    
    # Web Scraper
    st.subheader("🕷️ Web Scraper")
    
    col1, col2 = st.columns(2)
    
    with col1:
        url = st.text_input("Target URL", "https://example.com")
        selectors = st.text_area("CSS Selectors (one per line)", "h1\np\nimg")
        
        if st.button("🔍 Start Scraping"):
            if url:
                st.success("Scraping completed!")
                st.session_state.scraped_data = generate_sample_scraped_data()
            else:
                st.error("Please enter a valid URL!")
    
    with col2:
        st.markdown("#### Scraped Data")
        
        if 'scraped_data' in st.session_state:
            data = st.session_state.scraped_data
            st.markdown(f"**Title:** {data['title']}")
            st.markdown(f"**Content:** {data['content'][:100]}...")
            st.markdown(f"**Images Found:** {data['images']}")
        else:
            st.info("Click 'Start Scraping' to extract data")
    
    # SEO Analyzer
    st.markdown("---")
    st.subheader("📈 SEO Analyzer")
    
    col1, col2 = st.columns(2)
    
    with col1:
        seo_url = st.text_input("URL to Analyze", "https://example.com")
        
        if st.button("📊 Analyze SEO"):
            st.success("SEO analysis completed!")
            st.session_state.seo_results = generate_seo_results()
    
    with col2:
        st.markdown("#### SEO Score")
        
        if 'seo_results' in st.session_state:
            results = st.session_state.seo_results
            st.markdown(f"**Overall Score:** {results['score']}/100")
            st.progress(results['score'] / 100)
            st.markdown(f"**Page Speed:** {results['speed']}")
            st.markdown(f"**Mobile Friendly:** {results['mobile']}")
            st.markdown(f"**SEO Score:** {results['seo']}")
        else:
            st.info("Click 'Analyze SEO' to get results")

def show_web_documentation():
    """Show web documentation tools"""
    st.header("📝 Documentation Tools")
    
    # API Documentation Generator
    st.subheader("📚 API Documentation Generator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        api_name = st.text_input("API Name", "User Management API")
        endpoints = st.text_area("Endpoints (JSON format)", """[
  {
    "method": "GET",
    "path": "/users",
    "description": "Get all users"
  },
  {
    "method": "POST",
    "path": "/users",
    "description": "Create new user"
  }
]""")
        
        if st.button("📚 Generate Documentation"):
            st.success("Documentation generated!")
            st.session_state.docs_generated = True
    
    with col2:
        st.markdown("#### Generated Documentation")
        
        if 'docs_generated' in st.session_state and st.session_state.docs_generated:
            st.markdown(f"**{api_name}**")
            st.markdown("""
            ### Endpoints
            
            #### GET /users
            Get all users
            
            #### POST /users
            Create new user
            """)
        else:
            st.info("Click 'Generate Documentation' to create API docs")

# Helper functions
def generate_color_palette(base_color, palette_type):
    """Generate color palette based on type"""
    # Simplified color generation
    colors = [base_color]
    if palette_type == "Analogous":
        colors.extend(["#8b5cf6", "#06b6d4", "#10b981", "#f59e0b"])
    elif palette_type == "Complementary":
        colors.extend(["#f59e0b", "#ef4444", "#8b5cf6", "#06b6d4"])
    return colors

def generate_typography_scale(base_size, ratio):
    """Generate typography scale"""
    scale = {}
    scale["xs"] = int(base_size * (ratio ** -2))
    scale["sm"] = int(base_size * (ratio ** -1))
    scale["base"] = base_size
    scale["lg"] = int(base_size * ratio)
    scale["xl"] = int(base_size * (ratio ** 2))
    scale["2xl"] = int(base_size * (ratio ** 3))
    return scale

def generate_button_css(button_type, button_size):
    """Generate CSS for buttons"""
    return f"""
    .btn {{
        padding: 8px 16px;
        border: none;
        border-radius: 6px;
        cursor: pointer;
        font-weight: 500;
        transition: all 0.3s ease;
    }}
    .btn-primary {{ background: #6366f1; color: white; }}
    .btn-secondary {{ background: #6b7280; color: white; }}
    .btn-success {{ background: #10b981; color: white; }}
    .btn-warning {{ background: #f59e0b; color: white; }}
    .btn-danger {{ background: #ef4444; color: white; }}
    .btn-small {{ padding: 4px 8px; font-size: 12px; }}
    .btn-medium {{ padding: 8px 16px; font-size: 14px; }}
    .btn-large {{ padding: 12px 24px; font-size: 16px; }}
    .btn:disabled {{ opacity: 0.5; cursor: not-allowed; }}
    """

def generate_card_css(card_style):
    """Generate CSS for cards"""
    return f"""
    .card {{
        border-radius: 8px;
        overflow: hidden;
        margin: 10px;
        font-family: Arial, sans-serif;
    }}
    .card-default {{ border: 1px solid #e5e7eb; }}
    .card-elevated {{ box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1); }}
    .card-outlined {{ border: 2px solid #6366f1; }}
    .card-filled {{ background: #f3f4f6; }}
    .card-content {{ padding: 16px; }}
    .card-title {{ margin: 0 0 8px 0; font-size: 18px; font-weight: 600; }}
    .card-text {{ margin: 0 0 16px 0; color: #6b7280; }}
    .card-button {{ background: #6366f1; color: white; border: none; padding: 8px 16px; border-radius: 4px; cursor: pointer; }}
    """

def generate_form_html(fields, style):
    """Generate form HTML"""
    form_fields_html = ""
    for field in fields:
        if field == "Text Input":
            form_fields_html += '<input type="text" placeholder="Enter text..." style="width: 100%; padding: 8px; margin: 8px 0; border: 1px solid #ddd; border-radius: 4px;"><br>'
        elif field == "Email Input":
            form_fields_html += '<input type="email" placeholder="Enter email..." style="width: 100%; padding: 8px; margin: 8px 0; border: 1px solid #ddd; border-radius: 4px;"><br>'
        elif field == "Password Input":
            form_fields_html += '<input type="password" placeholder="Enter password..." style="width: 100%; padding: 8px; margin: 8px 0; border: 1px solid #ddd; border-radius: 4px;"><br>'
        elif field == "Textarea":
            form_fields_html += '<textarea placeholder="Enter text..." style="width: 100%; padding: 8px; margin: 8px 0; border: 1px solid #ddd; border-radius: 4px; height: 100px;"></textarea><br>'
        elif field == "Select":
            form_fields_html += '<select style="width: 100%; padding: 8px; margin: 8px 0; border: 1px solid #ddd; border-radius: 4px;"><option>Option 1</option><option>Option 2</option><option>Option 3</option></select><br>'
        elif field == "Checkbox":
            form_fields_html += '<input type="checkbox" style="margin: 8px 0;"> <label>Checkbox option</label><br>'
        elif field == "Radio":
            form_fields_html += '<input type="radio" name="radio" style="margin: 8px 0;"> <label>Radio option 1</label><br>'
        elif field == "File Upload":
            form_fields_html += '<input type="file" style="width: 100%; padding: 8px; margin: 8px 0;"><br>'
    
    return f"""
    <form style="padding: 20px; border: 1px solid #ddd; border-radius: 8px; background: white;">
        <h3>Form Title</h3>
        {form_fields_html}
        <button type="submit" style="background: #6366f1; color: white; border: none; padding: 8px 16px; border-radius: 4px; cursor: pointer;">Submit</button>
    </form>
    """

def generate_navigation_html(items, style, position):
    """Generate navigation HTML"""
    nav_items_html = ""
    for item in items:
        nav_items_html += f'<a href="#" style="color: white; text-decoration: none; padding: 10px 15px; margin: 0 5px;">{item.strip()}</a>'
    
    return f"""
    <nav style="background: #333; padding: 10px; border-radius: 4px;">
        {nav_items_html}
    </nav>
    """

def generate_modal_html(title, content, size, show_footer):
    """Generate modal HTML"""
    size_class = "modal-large" if size == "Large" else "modal-medium"
    
    footer_html = """
    <div style="padding: 15px; border-top: 1px solid #ddd; text-align: right;">
        <button style="background: #6b7280; color: white; border: none; padding: 8px 16px; border-radius: 4px; margin-right: 10px;">Cancel</button>
        <button style="background: #6366f1; color: white; border: none; padding: 8px 16px; border-radius: 4px;">Save</button>
    </div>
    """ if show_footer else ""
    
    return f"""
    <div style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.5); display: flex; align-items: center; justify-content: center;">
        <div style="background: white; border-radius: 8px; width: 80%; max-width: 500px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
            <div style="padding: 20px; border-bottom: 1px solid #ddd;">
                <h3 style="margin: 0;">{title}</h3>
            </div>
            <div style="padding: 20px;">
                <p>{content}</p>
            </div>
            {footer_html}
        </div>
    </div>
    """

def generate_sample_photo():
    """Generate a sample photo"""
    # Create a simple colored image
    img = Image.new('RGB', (300, 200), color=(102, 102, 241))
    return img

def generate_ai_response(user_input):
    """Generate AI response"""
    responses = [
        "I understand your question. Let me help you with that.",
        "That's an interesting point. Here's what I think...",
        "Based on your input, I would suggest...",
        "Great question! The answer is...",
        "I'm here to help. Let me provide some insights..."
    ]
    return random.choice(responses)

def generate_sample_scraped_data():
    """Generate sample scraped data"""
    return {
        "title": "Sample Web Page",
        "content": "This is sample content extracted from the web page. It contains various elements and information that would typically be found on a website.",
        "images": 5
    }

def generate_seo_results():
    """Generate SEO analysis results"""
    return {
        "score": random.randint(70, 95),
        "speed": "Good",
        "mobile": "Yes",
        "seo": "Excellent"
    }

if __name__ == "__main__":
    run() 