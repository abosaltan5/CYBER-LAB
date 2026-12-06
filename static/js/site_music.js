
"use strict";

/* CYBER LAB - Original 45s Intro Music */

document.addEventListener("DOMContentLoaded", function () {
    const DURATION = 45;
    const STORAGE_KEY = "cyberLabMusicState";

    let audioContext = null;
    let masterGain = null;
    let muted = false;
    let playing = false;
    let scheduled = [];

    const player = document.createElement("div");
    player.id = "cyber-lab-music";
    player.innerHTML = `
        <button type="button" class="cl-music-toggle"
                id="cl-music-toggle" aria-expanded="false">
            ♫
        </button>
        <div class="cl-music-panel" id="cl-music-panel" hidden>
            <div class="cl-music-title">CYBER LAB AUDIO</div>
            <div class="cl-music-library" id="cl-music-library">
                <button type="button" class="cl-music-section" data-category="arabic">الأغاني العربية</button>
                <button type="button" class="cl-music-section" data-category="foreign">الأغاني الأجنبية</button>
                <button type="button" class="cl-music-section" data-category="islamic/energetic">الأناشيد الإسلامية الحماسية</button>
                <button type="button" class="cl-music-section" data-category="islamic/calm">الأناشيد الإسلامية الهادئة</button>
            </div>
            <div class="cl-track-list" id="cl-track-list">
                <div class="cl-music-empty">اختر قسمًا لعرض المقاطع</div>
            </div>
            <div class="cl-audio-player">
                <div class="cl-music-note" id="cl-audio-title">لم يتم اختيار مقطع</div>
                <audio id="cl-audio-element" preload="metadata"></audio>
                <div class="cl-audio-time">
                    <span id="cl-audio-current">00:00</span>
                    <span id="cl-audio-duration">00:00</span>
                </div>
                <input class="cl-audio-progress" id="cl-audio-progress" type="range" min="0" max="100" value="0">
                <div class="cl-audio-controls">
                    <button type="button" id="cl-audio-prev" aria-label="السابق">⏮</button>
                    <button type="button" id="cl-audio-play">▶</button>
                    <button type="button" id="cl-audio-next" aria-label="التالي">⏭</button>
                </div>
                <input class="cl-audio-volume" id="cl-audio-volume" type="range" min="0" max="1" step="0.05" value="0.8" aria-label="مستوى الصوت">
            </div>
            <div class="cl-music-time" id="cl-music-time">00:00 / 00:45</div>
            <div class="cl-music-controls">
                <button id="cl-play">تشغيل</button>
                <button id="cl-stop">إيقاف</button>
                <button id="cl-mute">كتم الصوت</button>
            </div>
            <div class="cl-music-note" id="cl-music-note">
                موسيقى الموقع الأصلية
            </div>
        </div>
    `;

    document.body.appendChild(player);

    const playButton = document.getElementById("cl-play");
    const stopButton = document.getElementById("cl-stop");
    const muteButton = document.getElementById("cl-mute");
    const timeLabel = document.getElementById("cl-music-time");
    const noteLabel = document.getElementById("cl-music-note");
    const toggleButton = document.getElementById("cl-music-toggle");
    const musicPanel = document.getElementById("cl-music-panel");

    toggleButton.addEventListener("click", function () {
        musicPanel.hidden = !musicPanel.hidden;
        toggleButton.setAttribute(
            "aria-expanded",
            String(!musicPanel.hidden)
        );
    });



    // Full audio library player - separate from the original 45-second intro.
    const libraryElement = document.getElementById("cl-music-library");
    const trackListElement = document.getElementById("cl-track-list");
    const audioElement = document.getElementById("cl-audio-element");
    const audioTitle = document.getElementById("cl-audio-title");
    const audioPlayButton = document.getElementById("cl-audio-play");
    const audioPrevButton = document.getElementById("cl-audio-prev");
    const audioNextButton = document.getElementById("cl-audio-next");
    const audioProgress = document.getElementById("cl-audio-progress");
    const audioCurrent = document.getElementById("cl-audio-current");
    const audioDuration = document.getElementById("cl-audio-duration");
    const audioVolume = document.getElementById("cl-audio-volume");

    let currentTracks = [];
    let currentTrackIndex = -1;

    function formatAudioTime(value) {
        if (!Number.isFinite(value)) return "00:00";
        const minutes = Math.floor(value / 60);
        const seconds = Math.floor(value % 60);
        return `${String(minutes).padStart(2, "0")}:${String(seconds).padStart(2, "0")}`;
    }

    function renderTracks(tracks) {
        trackListElement.replaceChildren();

        if (!tracks.length) {
            const empty = document.createElement("div");
            empty.className = "cl-music-empty";
            empty.textContent = "لا توجد مقاطع في هذا القسم حاليًا";
            trackListElement.appendChild(empty);
            return;
        }

        tracks.forEach(function (track, index) {
            const button = document.createElement("button");
            button.type = "button";
            button.className = "cl-track";
            button.textContent = track.title;
            button.addEventListener("click", function () {
                playLibraryTrack(index);
            });
            trackListElement.appendChild(button);
        });
    }

    async function loadMusicCategory(category, button) {
        libraryElement.querySelectorAll(".cl-music-section").forEach(function (item) {
            item.classList.toggle("active", item === button);
        });

        trackListElement.innerHTML = '<div class="cl-music-empty">جارٍ تحميل المقاطع...</div>';

        try {
            const response = await fetch("/api/music-library");
            if (!response.ok) throw new Error("Library request failed");

            const library = await response.json();
            currentTracks = library[category]?.tracks || [];
            currentTrackIndex = -1;
            renderTracks(currentTracks);
        } catch {
            trackListElement.innerHTML = '<div class="cl-music-empty">تعذر تحميل المكتبة الصوتية</div>';
        }
    }

    async function playLibraryTrack(index) {
        if (index < 0 || index >= currentTracks.length) return;

        currentTrackIndex = index;
        const track = currentTracks[index];

        audioElement.src = track.url;
        audioTitle.textContent = track.title;
        audioPlayButton.textContent = "Ⅱ";

        trackListElement.querySelectorAll(".cl-track").forEach(function (item, itemIndex) {
            item.classList.toggle("active", itemIndex === index);
        });

        try {
            await audioElement.play();
        } catch {
            audioTitle.textContent = "تعذر تشغيل المقطع";
            audioPlayButton.textContent = "▶";
        }
    }

    libraryElement.querySelectorAll(".cl-music-section").forEach(function (button) {
        button.addEventListener("click", function () {
            loadMusicCategory(button.dataset.category, button);
        });
    });

    audioPlayButton.addEventListener("click", async function () {
        if (!audioElement.src) {
            if (currentTracks.length) await playLibraryTrack(0);
            return;
        }

        if (audioElement.paused) {
            try {
                await audioElement.play();
            } catch {}
        } else {
            audioElement.pause();
        }
    });

    audioPrevButton.addEventListener("click", function () {
        if (currentTracks.length) {
            playLibraryTrack((currentTrackIndex - 1 + currentTracks.length) % currentTracks.length);
        }
    });

    audioNextButton.addEventListener("click", function () {
        if (currentTracks.length) {
            playLibraryTrack((currentTrackIndex + 1) % currentTracks.length);
        }
    });

    audioElement.addEventListener("play", function () {
        audioPlayButton.textContent = "Ⅱ";
    });

    audioElement.addEventListener("pause", function () {
        audioPlayButton.textContent = "▶";
    });

    audioElement.addEventListener("loadedmetadata", function () {
        audioDuration.textContent = formatAudioTime(audioElement.duration);
    });

    audioElement.addEventListener("timeupdate", function () {
        audioCurrent.textContent = formatAudioTime(audioElement.currentTime);
        audioProgress.value = audioElement.duration
            ? (audioElement.currentTime / audioElement.duration) * 100
            : 0;
    });

    audioElement.addEventListener("ended", function () {
        if (currentTrackIndex + 1 < currentTracks.length) {
            playLibraryTrack(currentTrackIndex + 1);
        } else {
            audioPlayButton.textContent = "▶";
        }
    });

    audioProgress.addEventListener("input", function () {
        if (Number.isFinite(audioElement.duration)) {
            audioElement.currentTime = (Number(audioProgress.value) / 100) * audioElement.duration;
        }
    });

    audioVolume.addEventListener("input", function () {
        audioElement.volume = Number(audioVolume.value);
    });

    audioElement.volume = 0.8;

    function getState() {
        try {
            return JSON.parse(sessionStorage.getItem(STORAGE_KEY)) || {};
        } catch {
            return {};
        }
    }

    function saveState(state) {
        try {
            sessionStorage.setItem(STORAGE_KEY, JSON.stringify(state));
        } catch {}
    }

    function elapsedTime(state) {
        if (!state.startedAt) return 0;

        if (state.pausedAt) {
            return Math.max(0, state.pausedAt - state.startedAt);
        }

        return Math.max(0, (Date.now() - state.startedAt) / 1000);
    }

    function createTone(frequency, start, duration, volume, type) {
        const oscillator = audioContext.createOscillator();
        const gain = audioContext.createGain();

        oscillator.type = type || "sine";
        oscillator.frequency.value = frequency;

        gain.gain.setValueAtTime(0, start);
        gain.gain.linearRampToValueAtTime(volume, start + 0.4);
        gain.gain.setValueAtTime(volume, start + duration - 0.4);
        gain.gain.linearRampToValueAtTime(0, start + duration);

        oscillator.connect(gain);
        gain.connect(masterGain);

        oscillator.start(start);
        oscillator.stop(start + duration + 0.1);

        scheduled.push(oscillator);
    }

    function createMusic(offset) {
        const start = audioContext.currentTime + 0.15;
        const chords = [
            [130.81, 164.81, 196.00],
            [110.00, 146.83, 174.61],
            [123.47, 155.56, 185.00],
            [98.00, 130.81, 164.81]
        ];

        for (let i = Math.floor(offset / 4); i < 12; i++) {
            const position = i * 4;
            const chord = chords[i % chords.length];

            chord.forEach(function (frequency) {
                const eventTime = position - offset;

                if (eventTime >= -1) {
                    createTone(
                        frequency,
                        start + Math.max(0, eventTime),
                        3.8,
                        0.025,
                        "sine"
                    );
                }
            });
        }

        const melody = [
            392, 440, 523.25, 440,
            349.23, 392, 440, 523.25,
            493.88, 440, 392, 349.23,
            392, 523.25, 587.33, 523.25,
            440, 392, 349.23, 392,
            440, 523.25, 493.88, 392
        ];

        melody.forEach(function (frequency, index) {
            const position = index * 1.8 + 0.5;
            const eventTime = position - offset;

            if (eventTime >= -0.5 && position < DURATION) {
                createTone(
                    frequency,
                    start + Math.max(0, eventTime),
                    1.2,
                    0.018,
                    "triangle"
                );
            }
        });
    }

    async function startMusic() {
        let state = getState();

        if (state.stopped || state.completed) {
            state = {};
        }

        const offset = elapsedTime(state);

        if (offset >= DURATION) {
            saveState({ completed: true });
            finishMusic();
            return;
        }

        try {
            if (!audioContext) {
                const AudioClass =
                    window.AudioContext || window.webkitAudioContext;

                if (!AudioClass) {
                    noteLabel.textContent = "المتصفح لا يدعم تشغيل الموسيقى";
                    return;
                }

                audioContext = new AudioClass();
                masterGain = audioContext.createGain();
                masterGain.gain.value = 0.7;
                masterGain.connect(audioContext.destination);
            }

            await audioContext.resume();

            createMusic(offset);

            if (!state.startedAt) {
                state.startedAt = Date.now();
            }

            state.pausedAt = null;
            state.stopped = false;
            state.completed = false;

            saveState(state);

            playing = true;
            playButton.textContent = "متابعة";
            noteLabel.textContent = "الموسيقى قيد التشغيل";
            updateTime();
        } catch {
            noteLabel.textContent = "اضغط تشغيل للسماح بالصوت";
        }
    }

    function pauseMusic() {
        if (!audioContext || !playing) return;

        const state = getState();
        state.pausedAt = Date.now();
        saveState(state);

        audioContext.suspend();
        playing = false;
        playButton.textContent = "متابعة";
        noteLabel.textContent = "الموسيقى متوقفة مؤقتًا";
    }

    function stopMusic() {
        if (audioContext) {
            audioContext.close();
            audioContext = null;
            masterGain = null;
        }

        scheduled = [];
        playing = false;

        saveState({ stopped: true });

        playButton.textContent = "تشغيل";
        timeLabel.textContent = "00:00 / 00:45";
        noteLabel.textContent = "تم إيقاف الموسيقى";
    }

    function finishMusic() {
        playing = false;
        saveState({ completed: true });
        playButton.textContent = "انتهت الموسيقى";
        noteLabel.textContent = "شكرًا لزيارتك CYBER LAB";
    }

    function updateTime() {
        if (!playing) return;

        const state = getState();
        const elapsed = elapsedTime(state);

        if (elapsed >= DURATION) {
            if (audioContext) {
                audioContext.close();
                audioContext = null;
                masterGain = null;
            }

            finishMusic();
            return;
        }

        const seconds = Math.floor(elapsed);
        timeLabel.textContent =
            `00:${String(seconds).padStart(2, "0")} / 00:45`;

        window.setTimeout(updateTime, 500);
    }

    playButton.addEventListener("click", function () {
        if (playing) {
            pauseMusic();
        } else {
            startMusic();
        }
    });

    stopButton.addEventListener("click", stopMusic);

    muteButton.addEventListener("click", function () {
        muted = !muted;

        if (masterGain) {
            masterGain.gain.value = muted ? 0 : 0.7;
        }

        muteButton.textContent = muted ? "إلغاء الكتم" : "كتم الصوت";
    });

    const state = getState();

    if (state.stopped || state.completed) {
        noteLabel.textContent = "الموسيقى متوقفة";
    } else {
        startMusic();
    }
});
