# Advanced Chatbot with Smart Emotion Detection and Song Recommendations - Flask Web Server
from flask import Flask, request, jsonify
from flask_cors import CORS
import random
import re

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend connection

# Expanded emotion detection
emotion_patterns = {
    "joy": [
        "happy", "excited", "great", "awesome", "wonderful", "amazing", "fantastic", 
        "thrilled", "delighted", "cheerful", "joyful", "elated", "good", "excellent",
        "brilliant", "superb", "perfect", "love", "yay", "hooray", "celebrate"
    ],
    "sadness": [
        "sad", "depressed", "down", "upset", "disappointed", "heartbroken", "crying",
        "tears", "lonely", "miserable", "devastated", "grief", "sorrow", "blue",
        "terrible", "awful", "horrible", "worst", "hurt", "pain"
    ],
    "anger": [
        "angry", "mad", "furious", "annoyed", "irritated", "frustrated", "rage",
        "hate", "disgusted", "outraged", "livid", "pissed", "agitated", "steamed",
        "boiling", "infuriated", "enraged", "resentful"
    ],
    "fear": [
        "scared", "afraid", "terrified", "worried", "anxious", "nervous", "panic",
        "frightened", "alarmed", "concerned", "stressed", "overwhelmed", "fearful",
        "apprehensive", "uneasy", "troubled"
    ],
    "analytical": [
        "think", "analyze", "consider", "research", "study", "examine", "investigate",
        "logical", "rational", "systematic", "methodical", "strategic", "planning",
        "data", "facts", "evidence", "statistics"
    ],
    "confident": [
        "confident", "sure", "certain", "determined", "strong", "powerful", "capable",
        "ready", "prepared", "skilled", "competent", "assured", "bold", "fearless"
    ]
}

# Response templates for each emotion
response_templates = {
    "joy": [
        "That's fantastic! Your happiness is contagious! 🎉",
        "I love your positive energy! Keep that wonderful mood going! ✨", 
        "Amazing! It sounds like you're having a great time! 😊",
        "Your joy really brightens my day! What's making you so happy? 🌟"
    ],
    "sadness": [
        "I'm really sorry you're feeling this way. 😔 Things will get better.",
        "That sounds really tough. I'm here to listen if you want to talk more. 💙",
        "I understand how difficult this must be for you. You're not alone. 🤗",
        "It's okay to feel sad sometimes. Take care of yourself. 💜"
    ],
    "anger": [
        "I can hear that you're really frustrated right now. 😤",
        "That does sound really annoying! Want to tell me more about what happened? 🔥",
        "I understand why that would make you angry. Sometimes it helps to talk it out. 💢",
        "That's really frustrating! Take a deep breath - you've got this. 😠"
    ],
    "fear": [
        "It's completely normal to feel scared sometimes. You're brave for sharing this. 😰",
        "That sounds really worrying. What's been on your mind? 💭",
        "I hear that you're feeling anxious. Take it one step at a time. 🫂",
        "Fear can be overwhelming, but you're stronger than you think. 💪"
    ],
    "analytical": [
        "I appreciate your thoughtful approach to this! 🤔",
        "That's a very logical way to think about it. What conclusions are you drawing? 📊",
        "Your analytical thinking is impressive! Tell me more about your research. 🧠",
        "I love how systematically you're approaching this problem! 📋"
    ],
    "confident": [
        "I love your confidence! That determination will take you far! 💪",
        "You sound really sure of yourself - that's awesome! 🔥",
        "Your confidence is inspiring! What's your next move? ⚡",
        "That bold attitude is exactly what you need! Go for it! 🚀"
    ],
    "neutral": [
        "That's interesting! Tell me more about that. 🤗",
        "I see. How do you feel about that situation? 💭",
        "Thanks for sharing that with me. What else is on your mind? 😊",
        "Hmm, that's worth thinking about. What's your take on it? 🤔"
    ]
}

# Song recommendations based on emotions
song_data = {
    "joy": [
        {"name": "Happy", "artist": "Pharrell Williams"},
        {"name": "Good as Hell", "artist": "Lizzo"},
        {"name": "Can't Stop the Feeling", "artist": "Justin Timberlake"},
        {"name": "Walking on Sunshine", "artist": "Katrina and the Waves"},
        {"name": "Uptown Funk", "artist": "Bruno Mars"},
        {"name": "September", "artist": "Earth, Wind & Fire"},
        {"name": "I Gotta Feeling", "artist": "The Black Eyed Peas"}
    ],
    "sadness": [
        {"name": "Someone Like You", "artist": "Adele"},
        {"name": "Hurt", "artist": "Johnny Cash"},
        {"name": "Mad World", "artist": "Gary Jules"},
        {"name": "Black", "artist": "Pearl Jam"},
        {"name": "Tears in Heaven", "artist": "Eric Clapton"},
        {"name": "Skinny Love", "artist": "Bon Iver"},
        {"name": "The Night We Met", "artist": "Lord Huron"}
    ],
    "anger": [
        {"name": "Break Stuff", "artist": "Limp Bizkit"},
        {"name": "Killing in the Name", "artist": "Rage Against the Machine"},
        {"name": "Bodies", "artist": "Drowning Pool"},
        {"name": "Chop Suey!", "artist": "System of a Down"},
        {"name": "Last Resort", "artist": "Papa Roach"},
        {"name": "Du Hast", "artist": "Rammstein"},
        {"name": "Freak on a Leash", "artist": "Korn"}
    ],
    "fear": [
        {"name": "Breathe Me", "artist": "Sia"},
        {"name": "Heavy", "artist": "Linkin Park ft. Kiiara"},
        {"name": "Anxiety", "artist": "Julia Michaels"},
        {"name": "Stressed Out", "artist": "Twenty One Pilots"},
        {"name": "Sound of Silence", "artist": "Disturbed"},
        {"name": "Scars to Your Beautiful", "artist": "Alessia Cara"},
        {"name": "Be Still", "artist": "The Killers"}
    ],
    "analytical": [
        {"name": "Radioactive", "artist": "Imagine Dragons"},
        {"name": "Believer", "artist": "Imagine Dragons"},
        {"name": "The Sound of Silence", "artist": "Simon & Garfunkel"},
        {"name": "Comfortably Numb", "artist": "Pink Floyd"},
        {"name": "Losing My Religion", "artist": "R.E.M."},
        {"name": "Time", "artist": "Pink Floyd"},
        {"name": "Hotel California", "artist": "Eagles"}
    ],
    "confident": [
        {"name": "Stronger", "artist": "Kanye West"},
        {"name": "Confident", "artist": "Demi Lovato"},
        {"name": "Roar", "artist": "Katy Perry"},
        {"name": "Titanium", "artist": "David Guetta ft. Sia"},
        {"name": "Eye of the Tiger", "artist": "Survivor"},
        {"name": "We Are the Champions", "artist": "Queen"},
        {"name": "Unstoppable", "artist": "Sia"}
    ],
    "neutral": [
        {"name": "Shape of You", "artist": "Ed Sheeran"},
        {"name": "Blinding Lights", "artist": "The Weeknd"},
        {"name": "Watermelon Sugar", "artist": "Harry Styles"},
        {"name": "Levitating", "artist": "Dua Lipa"},
        {"name": "Good 4 U", "artist": "Olivia Rodrigo"},
        {"name": "As It Was", "artist": "Harry Styles"},
        {"name": "Anti-Hero", "artist": "Taylor Swift"}
    ]
}

def detect_emotion(message):
    """
    Advanced emotion detection using word patterns and intensity
    """
    message = message.lower()
    emotion_scores = {}
    
    # Initialize scores
    for emotion in emotion_patterns:
        emotion_scores[emotion] = 0
    
    # Score each emotion based on word matches
    for emotion, words in emotion_patterns.items():
        for word in words:
            if word in message:
                # Give higher scores for exact matches
                if f" {word} " in f" {message} ":
                    emotion_scores[emotion] += 2
                else:
                    emotion_scores[emotion] += 1
    
    # Find the emotion with the highest score
    max_score = max(emotion_scores.values())
    if max_score == 0:
        return "neutral"
    
    # Return the emotion with the highest score
    for emotion, score in emotion_scores.items():
        if score == max_score:
            return emotion
    
    return "neutral"

def get_response(emotion, context=None):
    """
    Get a response based on detected emotion and context
    """
    if emotion in response_templates:
        return random.choice(response_templates[emotion])
    else:
        return random.choice(response_templates["neutral"])

def get_song_recommendations(emotion, count=5):
    """
    Get song recommendations based on emotion
    """
    if emotion in song_data:
        songs = random.sample(song_data[emotion], min(count, len(song_data[emotion])))
        return songs
    else:
        songs = random.sample(song_data["neutral"], min(count, len(song_data["neutral"])))
        return songs

def get_similar_songs(target_song, target_artist, emotion="neutral"):
    """
    Get similar songs (simplified version - in real app, you'd use Spotify API or similar)
    """
    # For demo purposes, return random songs from the same emotion category
    all_songs = []
    for emotion_key, songs in song_data.items():
        all_songs.extend(songs)
    
    # Filter out the target song and return similar ones
    similar = [song for song in all_songs 
              if song["name"].lower() != target_song.lower() 
              and song["artist"].lower() != target_artist.lower()]
    
    return random.sample(similar, min(5, len(similar)))

# NEW ENDPOINTS TO MATCH FRONTEND

@app.route('/tone', methods=['POST'])
def analyze_tone():
    """
    Analyze the emotional tone of text
    """
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        if not text:
            return jsonify({
                'success': False,
                'error': 'No text provided'
            }), 400
        
        emotion = detect_emotion(text)
        
        return jsonify({
            'success': True,
            'tone': emotion,
            'confidence': 0.8  # Mock confidence score
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/response', methods=['POST'])
def get_chat_response():
    """
    Get chatbot response based on context and emotion
    """
    try:
        data = request.get_json()
        context = data.get('context', [])
        emotion = data.get('emotion', 'neutral')
        
        response = get_response(emotion, context)
        
        return jsonify({
            'success': True,
            'response': response,
            'emotion': emotion
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/songs', methods=['POST'])
def recommend_songs():
    """
    Get song recommendations based on emotion
    """
    try:
        data = request.get_json()
        
        # Handle different possible data formats
        if 'emotion' in data:
            emotion = data['emotion']
        elif 'message' in data:
            emotion = detect_emotion(data['message'])
        else:
            emotion = "neutral"
        
        songs = get_song_recommendations(emotion)
        
        return jsonify({
            'success': True,
            'emotion': emotion,
            'songs': songs,
            'tag': emotion,
            'status': 'success'
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'status': 'error'
        }), 400

@app.route('/similarsongs', methods=['POST'])
def get_similar_songs_endpoint():
    """
    Get similar songs based on a given track
    """
    try:
        data = request.get_json()
        track_name = data.get('track_name', '')
        artist_name = data.get('artist_name', '')
        
        if not track_name or not artist_name:
            return jsonify({
                'success': False,
                'error': 'Track name and artist name are required'
            }), 400
        
        similar_songs = get_similar_songs(track_name, artist_name)
        
        return jsonify({
            'success': True,
            'similar_songs': similar_songs
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# EXISTING ENDPOINTS (for backward compatibility)

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        message = data.get('message', '')
        
        # Detect emotion from message
        emotion = detect_emotion(message)
        
        # Get response and song recommendation
        response = get_response(emotion)
        songs = get_song_recommendations(emotion, 1)
        song = f"🎵 '{songs[0]['name']}' by {songs[0]['artist']}" if songs else "No song available"
        
        return jsonify({
            'emotion': emotion,
            'response': response,
            'song_recommendation': song,
            'status': 'success'
        })
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 400

@app.route('/random-song', methods=['GET'])
def random_song():
    try:
        random_emotion = random.choice(list(song_data.keys()))
        songs = get_song_recommendations(random_emotion, 1)
        song = f"🎵 '{songs[0]['name']}' by {songs[0]['artist']}" if songs else "No song available"
        
        return jsonify({
            'emotion': random_emotion,
            'song_recommendation': song,
            'status': 'success'
        })
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 400

@app.route('/', methods=['GET'])
def home():
    return '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Emotion-Based Song Recommender Chatbot</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }

        .container {
            width: 95%;
            max-width: 1400px;
            height: 90vh;
            background: rgba(255, 255, 255, 0.95);
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
            display: flex;
            overflow: hidden;
        }

        .chat-section {
            flex: 1;
            display: flex;
            flex-direction: column;
            border-right: 2px solid #e0e0e0;
        }

        .header {
            background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
            color: white;
            padding: 20px;
            text-align: center;
        }

        .emotion-display {
            background: #f8f9fa;
            padding: 15px;
            text-align: center;
            border-bottom: 1px solid #e0e0e0;
            font-weight: bold;
            color: #333;
        }

        .chat-messages {
            flex: 1;
            overflow-y: auto;
            padding: 20px;
            background: #fafafa;
        }

        .message {
            margin-bottom: 15px;
            padding: 12px 16px;
            border-radius: 20px;
            max-width: 80%;
            word-wrap: break-word;
        }

        .user-message {
            background: #007bff;
            color: white;
            margin-left: auto;
            border-bottom-right-radius: 5px;
        }

        .bot-message {
            background: #e9ecef;
            color: #333;
            margin-right: auto;
            border-bottom-left-radius: 5px;
        }

        .input-section {
            padding: 20px;
            background: white;
            border-top: 1px solid #e0e0e0;
            display: flex;
            gap: 10px;
        }

        .input-section input {
            flex: 1;
            padding: 12px 16px;
            border: 2px solid #ddd;
            border-radius: 25px;
            font-size: 16px;
            outline: none;
            transition: border-color 0.3s;
        }

        .input-section input:focus {
            border-color: #007bff;
        }

        .send-btn {
            padding: 12px 24px;
            background: #007bff;
            color: white;
            border: none;
            border-radius: 25px;
            cursor: pointer;
            font-size: 16px;
            transition: background-color 0.3s;
        }

        .send-btn:hover {
            background: #0056b3;
        }

        .songs-section {
            width: 400px;
            background: white;
            display: flex;
            flex-direction: column;
        }

        .songs-header {
            background: linear-gradient(135deg, #ff6b6b 0%, #ee5a52 100%);
            color: white;
            padding: 20px;
            text-align: center;
        }

        .songs-container {
            flex: 1;
            overflow-y: auto;
        }

        .recommended-songs, .similar-songs {
            padding: 20px;
        }

        .recommended-songs {
            border-bottom: 2px solid #f0f0f0;
        }

        .songs-list h3 {
            color: #333;
            margin-bottom: 15px;
            font-size: 18px;
        }

        .song-item {
            background: #f8f9fa;
            margin-bottom: 10px;
            padding: 15px;
            border-radius: 10px;
            cursor: pointer;
            transition: all 0.3s;
            border-left: 4px solid #007bff;
        }

        .song-item:hover {
            background: #e9ecef;
            transform: translateX(5px);
        }

        .song-name {
            font-weight: bold;
            color: #333;
            margin-bottom: 5px;
        }

        .song-artist {
            color: #666;
            font-size: 14px;
        }

        .loading {
            text-align: center;
            padding: 20px;
            color: #666;
        }

        .emotion-indicator {
            display: inline-block;
            padding: 8px 16px;
            border-radius: 20px;
            font-size: 14px;
            font-weight: bold;
            text-transform: uppercase;
        }

        .emotion-joy { background: #fff3cd; color: #856404; }
        .emotion-sadness { background: #d1ecf1; color: #0c5460; }
        .emotion-anger { background: #f8d7da; color: #721c24; }
        .emotion-confident { background: #d4edda; color: #155724; }
        .emotion-fear { background: #f8d7da; color: #721c24; }
        .emotion-analytical { background: #e2e3e5; color: #383d41; }
        .emotion-neutral { background: #e2e3e5; color: #383d41; }

        @media (max-width: 768px) {
            .container {
                flex-direction: column;
                height: 100vh;
                width: 100%;
                border-radius: 0;
            }
            
            .songs-section {
                width: 100%;
                height: 300px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="chat-section">
            <div class="header">
                <h1>🎵 Emotion-Based Song Recommender Chatbot</h1>
                <p>Chat with me and I'll recommend songs based on your mood!</p>
            </div>
            
            <div class="emotion-display">
                Current Emotion: <span class="emotion-indicator emotion-neutral" id="currentEmotion">Neutral</span>
            </div>
            
            <div class="chat-messages" id="chatMessages">
                <div class="message bot-message">
                    🤖 Hello! I'm your chatbot with emotion detection and song recommendations! 
                    I'll analyze your mood and suggest songs to match how you're feeling! 
                    Try saying something like "I'm feeling happy today!" or "I'm sad about something"
                </div>
            </div>
            
            <div class="input-section">
                <input type="text" id="messageInput" placeholder="Type your message here..." onkeypress="handleKeyPress(event)">
                <button class="send-btn" onclick="sendMessage()">Send</button>
            </div>
        </div>
        
        <div class="songs-section">
            <div class="songs-header">
                <h2>🎵 Song Recommendations</h2>
            </div>
            
            <div class="songs-container">
                <div class="recommended-songs">
                    <h3>Recommended for your mood:</h3>
                    <div id="recommendedSongs" class="loading">
                        Start chatting to get song recommendations!
                    </div>
                </div>
                
                <div class="similar-songs">
                    <h3>Similar songs:</h3>
                    <div id="similarSongs" class="loading">
                        Click on a recommended song to find similar ones!
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        let conversationContext = [];
        let currentEmotion = 'neutral';

        function handleKeyPress(event) {
            if (event.key === 'Enter') {
                sendMessage();
            }
        }

        async function sendMessage() {
            const input = document.getElementById('messageInput');
            const message = input.value.trim();
            
            if (!message) return;
            
            // Add user message to chat
            addMessage(message, 'user');
            input.value = '';
            
            // Add to conversation context
            conversationContext.push(message);
            if (conversationContext.length > 3) {
                conversationContext.shift(); // Keep only last 3 messages
            }
            
            try {
                // Step 1: Analyze tone
                const toneResponse = await fetch('/tone', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ text: message })
                });
                
                const toneData = await toneResponse.json();
                
                if (toneData.success) {
                    currentEmotion = toneData.tone;
                    updateEmotionDisplay(currentEmotion);
                    
                    // Step 2: Get chatbot response
                    const chatResponse = await fetch('/response', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({
                            context: conversationContext,
                            emotion: currentEmotion
                        })
                    });
                    
                    const chatData = await chatResponse.json();
                    
                    if (chatData.success) {
                        addMessage(chatData.response, 'bot');
                        
                        // Add bot response to context
                        conversationContext.push(chatData.response);
                        if (conversationContext.length > 3) {
                            conversationContext.shift();
                        }
                    }
                    
                    // Step 3: Get song recommendations
                    await getSongRecommendations(currentEmotion);
                } else {
                    addMessage('Sorry, I had trouble understanding your emotion. Could you try again?', 'bot');
                }
            } catch (error) {
                console.error('Error:', error);
                addMessage('Sorry, something went wrong. Please try again!', 'bot');
            }
        }

        function addMessage(text, sender) {
            const messagesContainer = document.getElementById('chatMessages');
            const messageDiv = document.createElement('div');
            messageDiv.className = `message ${sender}-message`;
            
            if (sender === 'bot') {
                // Add emotion emoji based on detected emotion
                const emoji = getEmotionEmoji(currentEmotion);
                messageDiv.innerHTML = `${emoji} ${text}`;
            } else {
                messageDiv.textContent = text;
            }
            
            messagesContainer.appendChild(messageDiv);
            messagesContainer.scrollTop = messagesContainer.scrollHeight;
        }

        function updateEmotionDisplay(emotion) {
            const emotionSpan = document.getElementById('currentEmotion');
            emotionSpan.textContent = emotion.charAt(0).toUpperCase() + emotion.slice(1);
            emotionSpan.className = `emotion-indicator emotion-${emotion}`;
        }

        function getEmotionEmoji(emotion) {
            const emojis = {
                'joy': '😊',
                'sadness': '😢',
                'anger': '😠',
                'confident': '💪',
                'fear': '😨',
                'analytical': '🤔',
                'tentative': '😐',
                'neutral': '🤖'
            };
            return emojis[emotion] || '🤖';
        }

        async function getSongRecommendations(emotion) {
            try {
                const response = await fetch('/songs', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ emotion: emotion })
                });
                
                const data = await response.json();
                
                if (data.success) {
                    displayRecommendedSongs(data.songs, data.tag);
                }
            } catch (error) {
                console.error('Error fetching songs:', error);
                document.getElementById('recommendedSongs').innerHTML = '<p class="loading">Error loading songs</p>';
            }
        }

        function displayRecommendedSongs(songs, tag) {
            const container = document.getElementById('recommendedSongs');
            
            if (songs.length === 0) {
                container.innerHTML = `<p class="loading">No songs found for ${tag} mood</p>`;
                return;
            }
            
            container.innerHTML = songs.map(song => `
                <div class="song-item" onclick="getSimilarSongs('${song.name}', '${song.artist}')">
                    <div class="song-name">🎵 ${song.name}</div>
                    <div class="song-artist">by ${song.artist}</div>
                </div>
            `).join('');
        }

        async function getSimilarSongs(trackName, artistName) {
            try {
                const response = await fetch('/similarsongs', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        track_name: trackName,
                        artist_name: artistName
                    })
                });
                
                const data = await response.json();
                
                if (data.success) {
                    displaySimilarSongs(data.similar_songs);
                }
            } catch (error) {
                console.error('Error fetching similar songs:', error);
                document.getElementById('similarSongs').innerHTML = '<p class="loading">Error loading similar songs</p>';
            }
        }

        function displaySimilarSongs(songs) {
            const container = document.getElementById('similarSongs');
            
            if (songs.length === 0) {
                container.innerHTML = '<p class="loading">No similar songs found</p>';
                return;
            }
            
            container.innerHTML = songs.map(song => `
                <div class="song-item">
                    <div class="song-name">🎵 ${song.name}</div>
                    <div class="song-artist">by ${song.artist}</div>
                </div>
            `).join('');
        }
    </script>
</body>
</html>'''

# Command line version (optional - for backward compatibility)
def main():
    """
    Main chatbot function with emotion detection and song recommendations
    """
    print("🤖 Hello! I'm your advanced chatbot with emotion detection and song recommendations!")
    print("🎵 I'll analyze your mood and suggest songs to match how you're feeling!")
    print("Type 'quit' to exit, or 'song' to get a random song recommendation.")
    print("-" * 70)
    
    conversation_history = []
    
    while True:
        user_message = input("You: ")
        
        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("🤖 Chatbot: Thanks for chatting! Hope you enjoyed the music recommendations! 🎵")
            break
        
        if user_message.lower() == 'song':
            random_emotion = random.choice(list(song_data.keys()))
            songs = get_song_recommendations(random_emotion, 1)
            song = f"🎵 '{songs[0]['name']}' by {songs[0]['artist']}"
            print(f"🤖 Chatbot: Here's a random song for you: {song}")
            continue
        
        # Add to conversation history
        conversation_history.append(user_message)
        if len(conversation_history) > 5:  # Keep last 5 messages for context
            conversation_history = conversation_history[-5:]
        
        # Detect emotion
        emotion = detect_emotion(user_message)
        
        # Get response
        response = get_response(emotion)
        
        # Get song recommendation
        songs = get_song_recommendations(emotion, 1)
        song = f"🎵 '{songs[0]['name']}' by {songs[0]['artist']}" if songs else "No song available"
        
        # Display results
        print(f"🤖 Chatbot (detected emotion: {emotion}): {response}")
        print(f"🎵 Song recommendation: {song}")
        print()

if __name__ == "__main__":
    import sys
    
    # Check if user wants web server or command line
    if len(sys.argv) > 1 and sys.argv[1] == '--cli':
        # Run command line version
        main()
    else:
        # Run Flask web server
        print("🤖 Starting Advanced Chatbot Web Server...")
        print("🎵 Server will run at: http://127.0.0.1:5000")
        print("🔗 This will connect to your frontend!")
        print("💡 Make sure to run this before opening your web page")
        print("📝 To run command line version, use: python3 advanced_chatbot.py --cli")
        
        app.run(
            host='127.0.0.1',
            port=5000,
            debug=True
        )