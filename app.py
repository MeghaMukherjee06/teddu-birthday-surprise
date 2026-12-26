
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
from PIL import Image
from io import BytesIO
import base64

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="A Surprise for Teddu 💗",
    page_icon="💗",
    layout="wide"
)

BASE_DIR = Path(__file__).parent
PHOTO_FOLDER = BASE_DIR / "assets" / "photos"
MUSIC_FOLDER = BASE_DIR / "assets" / "music"

BIRTHDAY_PHOTO = PHOTO_FOLDER / "teddu.jpeg"
FRIENDSHIP_SONG = MUSIC_FOLDER / "friendship.mpeg"


# ---------------- IMAGE PROCESSING ----------------

def image_to_base64(image_path, max_width=1100):
    with Image.open(image_path) as img:
        img = img.convert("RGB")

        if img.width > max_width:
            ratio = max_width / img.width
            new_height = int(img.height * ratio)
            img = img.resize((max_width, new_height))

        buffer = BytesIO()
        img.save(buffer, format="JPEG", quality=78, optimize=True)

        encoded = base64.b64encode(
            buffer.getvalue()
        ).decode("utf-8")

        return f"data:image/jpeg;base64,{encoded}"


# ---------------- CHECK FILES ----------------

if not BIRTHDAY_PHOTO.exists():
    st.error("Birthday photo teddu.jpeg nahi mili.")
    st.stop()

if not FRIENDSHIP_SONG.exists():
    st.error("friendship.mpeg nahi mili.")
    st.stop()

photo_files = sorted(
    [
        file for file in PHOTO_FOLDER.iterdir()
        if file.is_file()
        and file.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]
        and file.name.lower() != "teddu.jpeg"
    ],
    key=lambda file: file.name.lower()
)

if not photo_files:
    st.error("Memory photos nahi mili.")
    st.stop()


# ---------------- CONVERT MEDIA ----------------

birthday_photo = image_to_base64(BIRTHDAY_PHOTO)

memory_photos = [
    image_to_base64(photo)
    for photo in photo_files
]

song_bytes = FRIENDSHIP_SONG.read_bytes()

song_base64 = base64.b64encode(
    song_bytes
).decode("utf-8")


# ---------------- CREATE GALLERY SLIDES ----------------

gallery_slides = []

for page_number, start in enumerate(
    range(0, len(memory_photos), 10),
    start=1
):

    page_photos = memory_photos[start:start + 10]

    photo_cards = ""

    for photo in page_photos:
        photo_cards += f"""
            <div class="photo-card">
                <img src="{photo}" alt="A beautiful memory">
            </div>
        """

    gallery_slides.append(f"""
        <section class="slide gallery-slide">

            <div class="gallery-content">

                <div class="small-heading">
                    OUR LITTLE WORLD 💕
                </div>

                <h1>Memories with Teddu ✨</h1>

                <p class="gallery-subtitle">
                    Little moments, endless memories and lots of love!
                </p>

                <div class="photo-grid">
                    {photo_cards}
                </div>

                <div class="page-indicator">
                    Memory Page {page_number}
                </div>

                <div class="music-label">
                    🎵 Our Friendship Song is playing 💗
                </div>

            </div>

        </section>
    """)

gallery_html = "\n".join(gallery_slides)


# ---------------- WEBSITE HTML ----------------

website = r"""
<!DOCTYPE html>
<html>

<head>

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: 'Trebuchet MS', Arial, sans-serif;
    overflow: hidden;
    background: linear-gradient(135deg, #ffe0ed, #e7d9ff, #fff0f5);
}

.slide {
    display: none;
    width: 100%;
    height: 900px;
    min-height: 900px;
    padding: 30px 20px 85px;
    text-align: center;
    position: relative;
    overflow: hidden;
    background: linear-gradient(135deg, #ffe0ed, #e7d9ff, #fff0f5);
}

.slide.active {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    animation: fadeIn 0.7s ease;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: scale(0.98);
    }

    to {
        opacity: 1;
        transform: scale(1);
    }
}

h1 {
    color: #9c397c;
    font-size: 42px;
    margin: 12px 0;
}

p {
    color: #75446b;
    font-size: 19px;
    line-height: 1.7;
}

.small-heading {
    color: #b36a91;
    letter-spacing: 4px;
    font-size: 13px;
    font-weight: bold;
}

.heart {
    font-size: 48px;
    animation: heartbeat 1.5s infinite;
}

@keyframes heartbeat {
    0%, 100% {
        transform: scale(1);
    }

    50% {
        transform: scale(1.18);
    }
}

/* WELCOME */

.welcome-content {
    max-width: 700px;
}

.welcome-content h1 {
    font-size: 55px;
}

.welcome-content p {
    font-size: 21px;
}

.main-button {
    background: linear-gradient(135deg, #e76ca5, #a875d8);
    color: white;
    border: none;
    border-radius: 35px;
    padding: 15px 32px;
    font-size: 17px;
    cursor: pointer;
    margin-top: 25px;
    box-shadow: 0 7px 20px #c17bb755;
    transition: 0.3s;
}

.main-button:hover {
    transform: scale(1.07);
}

/* COUNTDOWN */

.count-number {
    font-size: 150px;
    font-weight: bold;
    color: #c34d92;
    text-shadow: 0 8px 20px #e6a1c5;
    animation: pop 1s infinite;
}

@keyframes pop {
    0%, 100% {
        transform: scale(1);
    }

    50% {
        transform: scale(1.12);
    }
}

/* BIRTHDAY */

.birthday-photo {
    width: 220px;
    height: 270px;
    object-fit: cover;
    border: 9px solid white;
    border-radius: 22px;
    box-shadow: 0 10px 30px #a75d9766;
    transform: rotate(-3deg);
    animation: photoPop 1.2s ease;
}

@keyframes photoPop {
    from {
        opacity: 0;
        transform: scale(0.5) rotate(-12deg);
    }

    to {
        opacity: 1;
        transform: scale(1) rotate(-3deg);
    }
}

.birthday-title {
    font-size: 48px;
    margin: 18px 0 5px;
    color: #d34b91;
}

.birthday-subtitle {
    margin: 0 0 15px;
}

/* STORY */

.story-box {
    max-width: 760px;
    padding: 35px;
    background: #ffffffb8;
    border: 2px solid white;
    border-radius: 25px;
    box-shadow: 0 10px 35px #a77bb333;
}

.story-box p {
    font-size: 18px;
    line-height: 1.8;
}

.story-title {
    font-size: 40px;
}

/* GALLERY */

.gallery-slide {
    padding: 22px 25px 85px;
    justify-content: flex-start !important;
}

.gallery-content {
    width: 100%;
    max-width: 1100px;
    margin: 0 auto;
}

.gallery-content h1 {
    font-size: 34px;
    margin: 7px 0;
}

.gallery-subtitle {
    font-size: 16px;
    margin: 4px 0 17px;
}

.photo-grid {
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 13px;
    width: 100%;
    max-width: 1050px;
    margin: 10px auto;
}

.photo-card {
    height: 235px;
    background: white;
    padding: 8px 8px 13px;
    border-radius: 8px;
    box-shadow: 0 5px 17px #8e609944;
    animation: photoFloat 3s ease-in-out infinite;
    transition: 0.3s;
}

.photo-card:nth-child(even) {
    transform: rotate(2deg);
    animation-delay: 0.4s;
}

.photo-card:nth-child(odd) {
    transform: rotate(-2deg);
}

.photo-card:hover {
    transform: scale(1.07) rotate(0deg);
    z-index: 5;
}

.photo-card img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    border-radius: 4px;
}

@keyframes photoFloat {
    0%, 100% {
        margin-top: 0;
    }

    50% {
        margin-top: -5px;
    }
}

.page-indicator {
    color: #a05b89;
    font-size: 14px;
    margin: 7px 0;
}

.music-label {
    color: #904d80;
    font-size: 14px;
    font-weight: bold;
    margin-top: 8px;
}

/* FINAL */

.final-title {
    font-size: 54px;
}

.final-message {
    max-width: 650px;
    font-size: 21px;
}

.final-heart {
    font-size: 85px;
    animation: heartbeat 1.3s infinite;
}

/* NAVIGATION */

.navigation {
    position: fixed;
    bottom: 17px;
    left: 0;
    width: 100%;
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 15px;
    z-index: 100;
    pointer-events: none;
}

.navigation button {
    pointer-events: auto;
    border: none;
    padding: 11px 25px;
    border-radius: 25px;
    background: #a66bc7;
    color: white;
    font-size: 15px;
    cursor: pointer;
    box-shadow: 0 4px 12px #8c4d9a55;
}

.navigation button:disabled {
    opacity: 0.35;
    cursor: not-allowed;
}

.slide-counter {
    color: #8f4e80;
    font-size: 13px;
    background: #ffffffbb;
    padding: 8px 13px;
    border-radius: 20px;
}

/* SPARKLES */

.sparkle {
    position: absolute;
    color: #e5a33b;
    font-size: 22px;
    animation: sparkle 2.5s infinite;
    pointer-events: none;
}

@keyframes sparkle {
    0%, 100% {
        opacity: 0.3;
        transform: scale(0.8);
    }

    50% {
        opacity: 1;
        transform: scale(1.3);
    }
}

/* MOBILE */

@media (max-width: 700px) {

    .slide {
        height: 900px;
        min-height: 900px;
        padding: 18px 12px 85px;
    }

    h1 {
        font-size: 31px;
    }

    .welcome-content h1 {
        font-size: 39px;
    }

    .count-number {
        font-size: 110px;
    }

    .birthday-title {
        font-size: 34px;
    }

    .birthday-photo {
        width: 175px;
        height: 215px;
    }

    .story-box {
        padding: 20px;
    }

    .story-box p {
        font-size: 15px;
    }

    .story-title {
        font-size: 30px;
    }

    .gallery-slide {
        padding: 15px 10px 85px;
    }

    .gallery-content h1 {
        font-size: 25px;
    }

    .gallery-subtitle {
        font-size: 13px;
        margin-bottom: 10px;
    }

    .photo-grid {
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 8px;
    }

    .photo-card {
        height: 135px;
        padding: 5px 5px 8px;
    }

    .final-title {
        font-size: 38px;
    }

    .final-message {
        font-size: 17px;
    }
}

</style>

</head>

<body>

<!-- SLIDE 1 -->

<section class="slide active" id="welcomeSlide">

    <div class="sparkle" style="top:12%;left:12%">✦</div>
    <div class="sparkle" style="top:20%;right:15%">✧</div>
    <div class="sparkle" style="bottom:20%;left:20%">✦</div>
    <div class="sparkle" style="bottom:15%;right:18%">✧</div>

    <div class="welcome-content">

        <div class="heart">💗</div>

        <div class="small-heading">
            A LITTLE SURPRISE FOR SOMEONE SPECIAL
        </div>

        <h1>Hey, Teddu! 🧸</h1>

        <p>
            Someone very special deserves a very special surprise.
            So, I made something just for you!
        </p>

        <button class="main-button" onclick="startCountdown()">
            Open Your Surprise ✨
        </button>

    </div>

</section>


<!-- SLIDE 2 -->

<section class="slide" id="countdownSlide">

    <div class="small-heading">GET READY, TEDDU!</div>

    <h1>Something Special Is Coming...</h1>

    <div class="count-number" id="countNumber">3</div>

    <p>Because today is all about YOU! 💕</p>

</section>


<!-- SLIDE 3: BIRTHDAY -->

<section class="slide" id="birthdaySlide">

    <div class="sparkle" style="top:10%;left:10%">✦</div>
    <div class="sparkle" style="top:15%;right:10%">✧</div>

    <img
        class="birthday-photo"
        src="__BIRTHDAY_PHOTO__"
        alt="Teddu"
    >

    <h1 class="birthday-title">
        Happy Birthday, Teddu! 🎂
    </h1>

    <p class="birthday-subtitle">
        May your day be filled with love, laughter and happiness! 💗
    </p>

    <p style="font-size:14px">
        A little birthday melody, just for you! ✨
    </p>

</section>


<!-- SLIDE 4: STORY -->

<section class="slide" id="storySlide">

    <div class="story-box">

        <div class="heart">💕</div>

        <h1 class="story-title">Our Little Story</h1>

        <p>
            From being classmates in Class 9 to becoming such an important
            part of each other's lives, it's been almost six beautiful years
            of friendship, laughter, silly moments, endless talks and memories
            I'll always cherish.

            We've shared so many little moments that might seem ordinary to
            others but mean so much to me.

            I don't know what the future holds, but I genuinely hope we keep
            making memories, laughing at our silly jokes and standing by each
            other through every phase of life.

            Thank you for being you, Teddu. Here's to another year of
            friendship, happiness and countless adventures. Love you! 💗
        </p>

        <div class="music-label">
            🎵 Our Friendship Song is playing 💗
        </div>

    </div>

</section>


<!-- MEMORY GALLERY -->

__GALLERY_SLIDES__


<!-- FINAL SLIDE -->

<section class="slide" id="finalSlide">

    <div class="final-heart">💗</div>

    <h1 class="final-title">
        Forever My Teddu! 🧸
    </h1>

    <p class="final-message">
        No matter where life takes us, I hope we always stay connected
        through our laughter, memories and endless conversations.
        Thank you for being a beautiful part of my life.
    </p>

    <h2 style="color:#c34d92">
        Love you always! 💕
    </h2>

    <p>
        Here's to us and all the memories yet to come! ✨
    </p>

    <button class="main-button" onclick="goToSlide(0)">
        Relive the Surprise 💗
    </button>

</section>


<!-- PERSISTENT FRIENDSHIP AUDIO -->

<audio id="friendshipAudio" preload="auto">
    <source
        src="data:audio/mpeg;base64,__FRIENDSHIP_SONG__"
        type="audio/mpeg"
    >
</audio>


<!-- NAVIGATION -->

<div class="navigation">

    <button id="backButton" onclick="previousSlide()">
        ← Back
    </button>

    <span class="slide-counter" id="slideCounter"></span>

    <button id="nextButton" onclick="nextSlide()">
        Next →
    </button>

</div>


<script>

// ---------------- SLIDE NAVIGATION ----------------

const slides = Array.from(document.querySelectorAll(".slide"));

let currentSlide = 0;
let countdownTimer = null;

const friendshipAudio =
    document.getElementById("friendshipAudio");

let friendshipUnlocked = false;


// ---------------- SHOW SLIDE ----------------

function showSlide(index) {

    if (index < 0 || index >= slides.length) {
        return;
    }

    currentSlide = index;

    slides.forEach((slide, i) => {
        slide.classList.toggle(
            "active",
            i === currentSlide
        );
    });

    document.getElementById("backButton").disabled =
        currentSlide === 0;

    document.getElementById("nextButton").disabled =
        currentSlide === slides.length - 1;

    document.getElementById("slideCounter").textContent =
        "Slide " + (currentSlide + 1) +
        " of " + slides.length;

    // Friendship song becomes audible on Slide 4.
    if (index === 3) {
        friendshipAudio.muted = false;
        friendshipAudio.volume = 1;
    }
}


// ---------------- GO TO SLIDE ----------------

function goToSlide(index) {

    if (index === 0) {

        // Stop and reset friendship song ONLY on Relive.
        friendshipAudio.pause();
        friendshipAudio.currentTime = 0;
        friendshipAudio.muted = true;

        friendshipUnlocked = false;

    }

    showSlide(index);
}


// ---------------- NEXT / BACK ----------------

function nextSlide() {

    if (currentSlide < slides.length - 1) {
        showSlide(currentSlide + 1);
    }

}


function previousSlide() {

    if (currentSlide > 0) {
        showSlide(currentSlide - 1);
    }

}


// ---------------- COUNTDOWN ----------------

function startCountdown() {

    if (countdownTimer) {
        clearInterval(countdownTimer);
    }

    // Start the friendship audio silently during the user's click.
    // This helps prepare audio playback for browsers that restrict autoplay.
    friendshipAudio.muted = true;
    friendshipAudio.volume = 0;

    friendshipAudio.play()
        .then(() => {
            friendshipUnlocked = true;
        })
        .catch(() => {
            friendshipUnlocked = false;
        });

    showSlide(1);

    let count = 3;

    document.getElementById("countNumber").textContent = count;

    countdownTimer = setInterval(() => {

        count--;

        if (count > 0) {

            document.getElementById("countNumber").textContent =
                count;

        } else {

            clearInterval(countdownTimer);
            countdownTimer = null;

            document.getElementById("countNumber").textContent =
                "🎉";

            setTimeout(() => {
                showSlide(2);
            }, 600);

        }

    }, 1000);

}


// ---------------- BIRTHDAY TUNE ----------------

function playBirthdayTune() {

    try {

        const AudioContext =
            window.AudioContext || window.webkitAudioContext;

        const context = new AudioContext();

        const notes = [
            [392, 0],
            [392, 0.3],
            [440, 0.6],
            [392, 0.9],
            [523, 1.2],
            [494, 1.7],

            [392, 2.3],
            [392, 2.6],
            [440, 2.9],
            [392, 3.2],
            [587, 3.5],
            [523, 4.0],

            [392, 4.6],
            [392, 4.9],
            [784, 5.2],
            [659, 5.5],
            [523, 5.8],
            [494, 6.1],
            [440, 6.4],

            [698, 7.0],
            [698, 7.3],
            [659, 7.6],
            [523, 7.9],
            [587, 8.2],
            [523, 8.6]
        ];

        notes.forEach(([frequency, start]) => {

            const oscillator = context.createOscillator();
            const gain = context.createGain();

            oscillator.type = "sine";
            oscillator.frequency.value = frequency;

            oscillator.connect(gain);
            gain.connect(context.destination);

            gain.gain.setValueAtTime(
                0.0001,
                context.currentTime + start
            );

            gain.gain.exponentialRampToValueAtTime(
                0.18,
                context.currentTime + start + 0.05
            );

            gain.gain.exponentialRampToValueAtTime(
                0.0001,
                context.currentTime + start + 0.28
            );

            oscillator.start(context.currentTime + start);
            oscillator.stop(context.currentTime + start + 0.3);

        });

    } catch (error) {

        alert("Please try clicking the birthday tune again.");

    }

}


// ---------------- INITIAL SETUP ----------------

showSlide(0);

</script>

</body>
</html>
"""

# ---------------- INSERT MEDIA ----------------

website = website.replace(
    "__BIRTHDAY_PHOTO__",
    birthday_photo
)

website = website.replace(
    "__FRIENDSHIP_SONG__",
    song_base64
)

website = website.replace(
    "__GALLERY_SLIDES__",
    gallery_html
)


# ---------------- DISPLAY WEBSITE ----------------

components.html(
    website,
    height=920,
    scrolling=False
)
