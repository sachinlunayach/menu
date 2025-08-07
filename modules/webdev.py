import streamlit as st
import streamlit.components.v1 as components
import json
import requests
import base64
import io
from PIL import Image

def run():
    """Main function to run the web development module"""
    
    st.title("🌐 Web Development & JavaScript Tools")
    st.markdown("Comprehensive web development tools with JavaScript functionality")
    
    # Sidebar navigation
    st.sidebar.title("🛠️ Web Dev Tools")
    
    tool_category = st.sidebar.selectbox(
        "Select Category:",
        ["📷 Media Capture", "🎤 Speech & Audio", "🤖 AI Integration", "📱 Social Media", "🔍 Search & Scraping", "📝 Documentation"]
    )
    
    if tool_category == "📷 Media Capture":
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

def show_media_capture():
    """Show media capture tools"""
    st.header("📷 Media Capture Tools")
    st.markdown("""
    ### JavaScript Media Capture Functionality
    - **Access camera and take photo**
    - **Record video and send via email**
    - **Live stream camera**
    """)
    st.code("""
    // Access camera and take photo
    async function accessCamera() {
        const stream = await navigator.mediaDevices.getUserMedia({ video: true });
        document.getElementById('video').srcObject = stream;
    }
    function takePhoto() {
        const video = document.getElementById('video');
        const canvas = document.getElementById('canvas');
        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;
        canvas.getContext('2d').drawImage(video, 0, 0);
        return canvas.toDataURL('image/png');
    }
    // Live stream camera
    // Just use <video autoplay> with getUserMedia
    """, language="javascript")
    st.markdown("---")
    st.subheader("Send Captured Photo/Video via Email (API)")
    st.code("""
    // Use EmailJS or backend API to send image/video
    // Example with EmailJS (client-side):
    emailjs.send('service_id', 'template_id', {
      to_email: 'recipient@example.com',
      message: 'See attached photo',
      attachment: photoDataUrl
    });
    """, language="javascript")
    st.markdown("---")
    st.subheader("Record Video and Send via Email")
    st.code("""
    // Use MediaRecorder API to record video
    let mediaRecorder, recordedChunks = [];
    async function startRecording() {
      const stream = await navigator.mediaDevices.getUserMedia({ video: true, audio: true });
      mediaRecorder = new MediaRecorder(stream);
      mediaRecorder.ondataavailable = e => recordedChunks.push(e.data);
      mediaRecorder.onstop = () => {
        const blob = new Blob(recordedChunks, { type: 'video/webm' });
        // send blob via API/email
      };
      mediaRecorder.start();
    }
    function stopRecording() { mediaRecorder.stop(); }
    """, language="javascript")

def show_speech_audio():
    """Show speech and audio tools"""
    st.header("🎤 Speech & Audio Tools")
    
    st.markdown("""
    ### JavaScript Speech Recognition and Audio Processing
    
    This section provides JavaScript code for microphone access and speech-to-text conversion.
    """)
    
    # Speech Recognition
    st.subheader("🎤 Speech Recognition")
    
    speech_code = """
    // Speech recognition using Web Speech API
    function startSpeechRecognition() {
        if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
            const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
            const recognition = new SpeechRecognition();
            
            recognition.continuous = true;
            recognition.interimResults = true;
            recognition.lang = 'en-US';
            
            recognition.onresult = (event) => {
                let finalTranscript = '';
                let interimTranscript = '';
                
                for (let i = event.resultIndex; i < event.results.length; i++) {
                    const transcript = event.results[i][0].transcript;
                    if (event.results[i].isFinal) {
                        finalTranscript += transcript;
                    } else {
                        interimTranscript += transcript;
                    }
                }
                
                document.getElementById('finalTranscript').textContent = finalTranscript;
                document.getElementById('interimTranscript').textContent = interimTranscript;
            };
            
            recognition.onerror = (event) => {
                console.error('Speech recognition error:', event.error);
            };
            
            recognition.start();
        } else {
            alert('Speech recognition not supported in this browser');
        }
    }
    
    // Text-to-Speech
    function speakText(text) {
        if ('speechSynthesis' in window) {
            const utterance = new SpeechSynthesisUtterance(text);
            utterance.lang = 'en-US';
            speechSynthesis.speak(utterance);
        } else {
            alert('Text-to-speech not supported in this browser');
        }
    }
    """
    
    st.code(speech_code, language="javascript")
    
    # Audio Recording
    st.subheader("🎵 Audio Recording")
    
    audio_code = """
    let audioRecorder;
    let audioChunks = [];
    
    async function startAudioRecording() {
        try {
            const stream = await navigator.mediaDevices.getUserMedia({ 
                audio: true 
            });
            
            audioRecorder = new MediaRecorder(stream);
            
            audioRecorder.ondataavailable = (event) => {
                if (event.data.size > 0) {
                    audioChunks.push(event.data);
                }
            };
            
            audioRecorder.onstop = () => {
                const blob = new Blob(audioChunks, { type: 'audio/wav' });
                const url = URL.createObjectURL(blob);
                const audio = document.getElementById('recordedAudio');
                audio.src = url;
                audio.style.display = 'block';
            };
            
            audioRecorder.start();
        } catch (error) {
            console.error('Error recording audio:', error);
        }
    }
    
    function stopAudioRecording() {
        if (audioRecorder && audioRecorder.state !== 'inactive') {
            audioRecorder.stop();
        }
    }
    """
    
    st.code(audio_code, language="javascript")

def show_ai_integration():
    """Show AI integration tools"""
    st.header("🤖 AI Integration Tools")
    
    st.markdown("""
    ### JavaScript AI Integration
    
    This section provides JavaScript code for integrating with AI services like ChatGPT.
    """)
    
    # ChatGPT Integration
    st.subheader("🤖 ChatGPT Integration")
    
    chatgpt_code = """
    // ChatGPT API integration
    async function sendToChatGPT(prompt, apiKey) {
        try {
            const response = await fetch('https://api.openai.com/v1/chat/completions', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${apiKey}`
                },
                body: JSON.stringify({
                    model: 'gpt-3.5-turbo',
                    messages: [
                        { role: 'user', content: prompt }
                    ],
                    max_tokens: 1000
                })
            });
            
            const data = await response.json();
            return data.choices[0].message.content;
        } catch (error) {
            console.error('Error calling ChatGPT:', error);
            return 'Error: Unable to get response from ChatGPT';
        }
    }
    
    // Voice input to ChatGPT
    async function voiceToChatGPT() {
        const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
        recognition.lang = 'en-US';
        
        recognition.onresult = async (event) => {
            const transcript = event.results[0][0].transcript;
            document.getElementById('voiceInput').textContent = transcript;
            
            const response = await sendToChatGPT(transcript, 'your-api-key');
            document.getElementById('chatGPTResponse').textContent = response;
        };
        
        recognition.start();
    }
    
    // Image generation with ChatGPT
    async function generateImage(prompt, apiKey) {
        try {
            const response = await fetch('https://api.openai.com/v1/images/generations', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${apiKey}`
                },
                body: JSON.stringify({
                    prompt: prompt,
                    n: 1,
                    size: '1024x1024'
                })
            });
            
            const data = await response.json();
            return data.data[0].url;
        } catch (error) {
            console.error('Error generating image:', error);
            return null;
        }
    }
    """
    
    st.code(chatgpt_code, language="javascript")
    
    # HTML Template for AI Integration
    st.subheader("📄 AI Integration HTML Template")
    
    ai_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>AI Integration Demo</title>
    </head>
    <body>
        <h1>ChatGPT Integration</h1>
        
        <div>
            <input type="text" id="promptInput" placeholder="Enter your prompt">
            <button onclick="sendPrompt()">Send to ChatGPT</button>
        </div>
        
        <div>
            <button onclick="voiceToChatGPT()">Voice Input</button>
            <p id="voiceInput"></p>
        </div>
        
        <div>
            <input type="text" id="imagePrompt" placeholder="Describe the image you want">
            <button onclick="generateImageFromPrompt()">Generate Image</button>
        </div>
        
        <div>
            <h3>ChatGPT Response:</h3>
            <p id="chatGPTResponse"></p>
        </div>
        
        <div>
            <h3>Generated Image:</h3>
            <img id="generatedImage" style="display: none;">
        </div>
    </body>
    </html>
    """
    
    st.code(ai_html, language="html")

def show_social_media():
    """Show social media integration tools"""
    st.header("📱 Social Media Integration")
    
    st.markdown("""
    ### JavaScript Social Media Integration
    
    This section provides JavaScript code for integrating with social media platforms.
    """)
    
    # Instagram Integration
    st.subheader("📸 Instagram Integration")
    
    instagram_code = """
    // Instagram sharing via URL scheme
    function shareToInstagram(imageUrl, caption) {
        const instagramUrl = `instagram://library?AssetPath=${encodeURIComponent(imageUrl)}&InstagramCaption=${encodeURIComponent(caption)}`;
        window.location.href = instagramUrl;
    }
    
    // Instagram Web API (requires authentication)
    async function postToInstagram(imageBlob, caption, accessToken) {
        try {
            // First, create a container
            const containerResponse = await fetch(`https://graph.facebook.com/v18.0/me/media`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    image_url: imageBlob,
                    caption: caption,
                    access_token: accessToken
                })
            });
            
            const containerData = await containerResponse.json();
            const creationId = containerData.id;
            
            // Then publish the container
            const publishResponse = await fetch(`https://graph.facebook.com/v18.0/me/media_publish`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    creation_id: creationId,
                    access_token: accessToken
                })
            });
            
            return await publishResponse.json();
        } catch (error) {
            console.error('Error posting to Instagram:', error);
        }
    }
    """
    
    st.code(instagram_code, language="javascript")
    
    # WhatsApp Integration
    st.subheader("📱 WhatsApp Integration")
    
    whatsapp_code = """
    // WhatsApp sharing via URL scheme
    function shareToWhatsApp(message, phoneNumber) {
        const whatsappUrl = `https://wa.me/${phoneNumber}?text=${encodeURIComponent(message)}`;
        window.open(whatsappUrl, '_blank');
    }
    
    // WhatsApp Web API (requires business account)
    async function sendWhatsAppMessage(phoneNumber, message, accessToken) {
        try {
            const response = await fetch(`https://graph.facebook.com/v18.0/YOUR_PHONE_NUMBER_ID/messages`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${accessToken}`
                },
                body: JSON.stringify({
                    messaging_product: 'whatsapp',
                    to: phoneNumber,
                    type: 'text',
                    text: {
                        body: message
                    }
                })
            });
            
            return await response.json();
        } catch (error) {
            console.error('Error sending WhatsApp message:', error);
        }
    }
    """
    
    st.code(whatsapp_code, language="javascript")

def show_search_scraping():
    """Show search and scraping tools"""
    st.header("🔍 Search & Scraping Tools")
    
    st.markdown("""
    ### JavaScript Search and Web Scraping
    
    This section provides JavaScript code for search functionality and web scraping.
    """)
    
    # Google Search Integration
    st.subheader("🔍 Google Search Integration")
    
    search_code = """
    // Google Search using Custom Search API
    async function searchGoogle(query, apiKey, searchEngineId) {
        try {
            const response = await fetch(`https://www.googleapis.com/customsearch/v1?key=${apiKey}&cx=${searchEngineId}&q=${encodeURIComponent(query)}`);
            const data = await response.json();
            return data.items || [];
        } catch (error) {
            console.error('Error searching Google:', error);
            return [];
        }
    }
    
    // Create search engine from search results
    function createSearchEngine(searchResults) {
        const searchEngine = {
            results: searchResults,
            search: function(query) {
                return this.results.filter(result => 
                    result.title.toLowerCase().includes(query.toLowerCase()) ||
                    result.snippet.toLowerCase().includes(query.toLowerCase())
                );
            }
        };
        return searchEngine;
    }
    
    // Web scraping using fetch
    async function scrapeWebsite(url) {
        try {
            const response = await fetch(url);
            const html = await response.text();
            
            // Parse HTML (you can use DOMParser in browser)
            const parser = new DOMParser();
            const doc = parser.parseFromString(html, 'text/html');
            
            // Extract links
            const links = Array.from(doc.querySelectorAll('a')).map(a => a.href);
            
            // Extract images
            const images = Array.from(doc.querySelectorAll('img')).map(img => img.src);
            
            // Extract text content
            const textContent = doc.body.textContent;
            
            return {
                links: links,
                images: images,
                textContent: textContent
            };
        } catch (error) {
            console.error('Error scraping website:', error);
        }
    }
    """
    
    st.code(search_code, language="javascript")
    
    # Drag and Drop
    st.subheader("🖱️ Drag and Drop")
    
    dragdrop_code = """
    // Drag and drop functionality
    function setupDragAndDrop() {
        const draggable = document.getElementById('draggable');
        const dropZone = document.getElementById('dropZone');
        
        draggable.addEventListener('dragstart', (e) => {
            e.dataTransfer.setData('text/plain', draggable.id);
        });
        
        dropZone.addEventListener('dragover', (e) => {
            e.preventDefault();
            dropZone.style.backgroundColor = '#e0e0e0';
        });
        
        dropZone.addEventListener('dragleave', (e) => {
            dropZone.style.backgroundColor = '#f0f0f0';
        });
        
        dropZone.addEventListener('drop', (e) => {
            e.preventDefault();
            const data = e.dataTransfer.getData('text/plain');
            const draggedElement = document.getElementById(data);
            dropZone.appendChild(draggedElement);
            dropZone.style.backgroundColor = '#f0f0f0';
        });
    }
    
    // HTML for drag and drop
    const dragDropHTML = `
    <div id="draggable" draggable="true" style="width: 100px; height: 100px; background: red; cursor: move;">
        Drag me
    </div>
    
    <div id="dropZone" style="width: 200px; height: 200px; border: 2px dashed #ccc; margin: 20px;">
        Drop zone
    </div>
    `;
    """
    
    st.code(dragdrop_code, language="javascript")

def show_web_documentation():
    """Show web development documentation"""
    st.header("📝 Web Development Documentation")
    
    st.markdown("""
    ### Web Development Best Practices and Documentation
    
    This section provides documentation and best practices for web development.
    """)
    
    # Best Practices
    st.subheader("✅ Best Practices")
    
    st.markdown("""
    ### JavaScript Best Practices:
    
    1. **Error Handling:**
       - Always use try-catch blocks for async operations
       - Provide meaningful error messages
       - Handle edge cases gracefully
    
    2. **Performance:**
       - Use event delegation for multiple elements
       - Debounce user input events
       - Optimize DOM queries with caching
    
    3. **Security:**
       - Validate all user inputs
       - Sanitize data before rendering
       - Use HTTPS for API calls
    
    4. **Accessibility:**
       - Use semantic HTML elements
       - Provide alt text for images
       - Ensure keyboard navigation
    """)
    
    # Common Patterns
    st.subheader("🔄 Common Patterns")
    
    patterns_code = """
    // Singleton Pattern
    class Singleton {
        constructor() {
            if (Singleton.instance) {
                return Singleton.instance;
            }
            Singleton.instance = this;
        }
    }
    
    // Observer Pattern
    class EventEmitter {
        constructor() {
            this.events = {};
        }
        
        on(event, callback) {
            if (!this.events[event]) {
                this.events[event] = [];
            }
            this.events[event].push(callback);
        }
        
        emit(event, data) {
            if (this.events[event]) {
                this.events[event].forEach(callback => callback(data));
            }
        }
    }
    
    // Module Pattern
    const MyModule = (function() {
        let privateVariable = 'private';
        
        function privateMethod() {
            return privateVariable;
        }
        
        return {
            publicMethod: function() {
                return privateMethod();
            }
        };
    })();
    """
    
    st.code(patterns_code, language="javascript")
    
    # API Documentation
    st.subheader("📚 API Documentation")
    
    st.markdown("""
    ### Common Web APIs:
    
    1. **MediaDevices API:**
       - `getUserMedia()` - Access camera/microphone
       - `enumerateDevices()` - List available devices
    
    2. **Web Speech API:**
       - `SpeechRecognition` - Speech-to-text
       - `SpeechSynthesis` - Text-to-speech
    
    3. **File API:**
       - `FileReader` - Read file contents
       - `Blob` - Handle binary data
    
    4. **Canvas API:**
       - 2D drawing and image manipulation
       - Video frame capture
    
    5. **WebRTC:**
       - Real-time communication
       - Peer-to-peer connections
    """) 