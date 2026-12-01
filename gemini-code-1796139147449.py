import base64

with open("seg_0 (1).mp3", "rb") as f:
    b64_audio = base64.b64encode(f.read()).decode("ascii")

with open("channel_244_online.html", "r", encoding="utf-8") as f:
    src_html = f.read()

narration_block = f'''
    <!-- ==================== WELCOME NARRATION (CHANNEL 244 ONLINE) ==================== -->
    <audio id="ch244-welcome-audio" preload="auto">
        <source src="data:audio/mpeg;base64,{b64_audio}" type="audio/mpeg" />
    </audio>

    <button id="ch244-replay-narration-btn" type="button" onclick="replayCh244WelcomeAudio()" title="השמע שוב את קריינות הפתיחה" style="position:fixed;bottom:3.75rem;left:1rem;z-index:45;" class="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-full bg-slate-950/90 hover:bg-slate-900 text-sky-300 border border-sky-400/45 text-xs font-bold shadow-xl backdrop-blur-md cursor-pointer transition-all">
        <i class="fa-solid fa-volume-high text-amber-400"></i>
        <span>🔊 קריינות פתיחה</span>
    </button>

    <script>
        (function () {{
            const audioEl = document.getElementById('ch244-welcome-audio');
            let hasPlayedWelcome = false;

            function playWelcomeAudio() {{
                if (!audioEl) return;
                audioEl.currentTime = 0;
                const p = audioEl.play();
                if (p && typeof p.then === 'function') {{
                    p.then(() => {{
                        hasPlayedWelcome = true;
                    }}).catch(() => {{}});
                }}
            }}

            window.replayCh244WelcomeAudio = function () {{
                hasPlayedWelcome = true;
                playWelcomeAudio();
            }};

            window.addEventListener('load', () => {{
                playWelcomeAudio();
            }});

            function onFirstUserGesture() {{
                if (hasPlayedWelcome) return;
                hasPlayedWelcome = true;
                playWelcomeAudio();
            }}

            document.addEventListener('click', onFirstUserGesture, {{ once: true }});
            document.addEventListener('touchstart', onFirstUserGesture, {{ once: true, passive: true }});
            document.addEventListener('keydown', onFirstUserGesture, {{ once: true }});
        }})();
    </script>
'''

assert "</body>" in src_html, "Missing </body>"
updated_html = src_html.replace("</body>", narration_block + "\n</body>", 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(updated_html)

print("Updated index.html successfully. Length:", len(updated_html))