(() => {
    const root = document.getElementById('mia-widget');
    if (!root) return;

    const panel = document.getElementById('mia-panel');
    const launcher = document.getElementById('mia-launcher');
    const answer = document.getElementById('mia-answer');
    const input = document.getElementById('mia-input');
    const form = document.getElementById('mia-form');
    const sendButton = document.getElementById('mia-send');
    const micButton = document.getElementById('mia-mic');
    const stateLabel = document.getElementById('mia-state-label');
    const fallback = document.getElementById('mia-fallback');
    const result = document.getElementById('mia-result');
    const chips = [...root.querySelectorAll('.mia-chip[data-action]')];

    let language = root.dataset.lang === 'hi' ? 'hi' : 'en';
    let recognition = null;
    let currentUtterance = null;
    let busy = false;

    const copy = {
        en: {
            title: 'CyberFit Expert', ready: 'Ready', listening: 'Listening', thinking: 'Checking message…', speaking: 'Speaking',
            tooltip: 'Ask Cyber Expert', launcher: 'Open CyberFit Expert', close: 'Close CyberFit Expert',
            intro: 'Describe a suspicious call, message, or offer. Your text is checked for scam indicators.',
            greeting: 'I can help check suspicious messages and explain immediate safety steps.',
            placeholder: 'Paste a message or describe what happened', analyze: 'Analyze', analyzing: 'Checking…',
            mic: 'Speak a message', call: 'Call 1930', risk: 'Risk level', stopTitle: 'STOP protocol',
            stop: ['Stop replying; do not click links, transfer money, share OTPs, or install remote-access apps.', 'Save the message, number, and payment details as evidence; verify through an official channel.', 'If money was lost or a payment is underway, contact your bank and call 1930 promptly.'],
            arrest: 'Digital Arrest call?', sms: 'Suspicious SMS/Link?', mule: 'Mule account offer?',
            arrestText: 'I received a suspicious digital arrest call. What should I do?',
            smsText: 'I received a suspicious SMS or link. How can I check it safely?',
            muleText: 'Someone offered money to use my bank account. Is this safe?',
            unsupported: 'Voice input is not supported in this browser. You can paste or type the message instead.',
            denied: 'Microphone access was denied. Allow microphone access in browser settings, or paste/type the message.',
            voiceError: 'Voice input could not start or did not capture speech. Please paste or type the message instead.',
            empty: 'Paste or type a message first.', network: 'Could not reach the analysis service. Please try again or paste/type the message; no risk result was generated.',
            genericError: 'The message could not be analyzed. Please try again or paste/type it later.',
            login: 'Sign in to analyze messages. ', loginLink: 'Go to sign in',
            noRisk: 'No risk result was returned.', noExplanation: 'Stay cautious with unknown senders and verify through official channels.',
            none: 'No common indicators detected.', callLabel: 'Call 1930'
        },
        hi: {
            title: 'साइबरफिट विशेषज्ञ', ready: 'तैयार', listening: 'सुन रहा है', thinking: 'जाँच जारी है…', speaking: 'बोल रहा है',
            tooltip: 'साइबर विशेषज्ञ से पूछें', launcher: 'साइबरफिट विशेषज्ञ खोलें', close: 'साइबरफिट विशेषज्ञ बंद करें',
            intro: 'संदिग्ध कॉल, संदेश या ऑफ़र के बारे में बताएं। आपके टेक्स्ट में धोखाधड़ी के संकेत जाँचे जाएँगे।',
            greeting: 'मैं संदिग्ध संदेश जाँचने और तुरंत सुरक्षा के कदम समझाने में मदद कर सकता हूँ।',
            placeholder: 'संदेश पेस्ट करें या बताएं कि क्या हुआ', analyze: 'जाँचें', analyzing: 'जाँच जारी…',
            mic: 'बोलकर संदेश दें', call: '1930 पर कॉल करें', risk: 'जोखिम स्तर', stopTitle: 'STOP सुरक्षा कदम',
            stop: ['जवाब देना बंद करें; लिंक न खोलें, पैसे न भेजें, OTP साझा न करें और रिमोट-एक्सेस ऐप इंस्टॉल न करें।', 'संदेश, नंबर और भुगतान विवरण सबूत के रूप में सुरक्षित रखें; आधिकारिक माध्यम से पुष्टि करें।', 'यदि पैसे गए हैं या भुगतान जारी है, तो तुरंत बैंक से संपर्क करें और 1930 पर कॉल करें।'],
            arrest: 'डिजिटल अरेस्ट कॉल?', sms: 'संदिग्ध SMS/लिंक?', mule: 'म्यूल अकाउंट ऑफ़र?',
            arrestText: 'मुझे डिजिटल अरेस्ट की संदिग्ध कॉल आई। मुझे क्या करना चाहिए?',
            smsText: 'मुझे संदिग्ध SMS या लिंक मिला। इसे सुरक्षित रूप से कैसे जाँचूँ?',
            muleText: 'किसी ने मेरा बैंक खाता इस्तेमाल करने के बदले पैसे देने की बात कही। क्या यह सुरक्षित है?',
            unsupported: 'इस ब्राउज़र में आवाज़ से इनपुट उपलब्ध नहीं है। संदेश पेस्ट या टाइप करें।',
            denied: 'माइक्रोफ़ोन की अनुमति नहीं मिली। ब्राउज़र सेटिंग में अनुमति दें या संदेश पेस्ट/टाइप करें।',
            voiceError: 'आवाज़ इनपुट शुरू नहीं हो सका या आवाज़ समझ नहीं आई। कृपया संदेश पेस्ट या टाइप करें।',
            empty: 'पहले संदेश पेस्ट या टाइप करें।', network: 'जाँच सेवा से संपर्क नहीं हो सका। फिर कोशिश करें या संदेश पेस्ट/टाइप करें; जोखिम का कोई परिणाम नहीं मिला।',
            genericError: 'संदेश की जाँच नहीं हो सकी। फिर कोशिश करें या बाद में संदेश पेस्ट/टाइप करें।',
            login: 'संदेश जाँचने के लिए साइन इन करें। ', loginLink: 'साइन इन करें',
            noRisk: 'जोखिम का परिणाम नहीं मिला।', noExplanation: 'अज्ञात भेजने वालों से सावधान रहें और आधिकारिक माध्यम से पुष्टि करें।',
            none: 'कोई सामान्य संकेत नहीं मिला।', callLabel: '1930 पर कॉल करें'
        }
    };

    const text = (key) => copy[language][key];

    function setState(state) {
        root.dataset.state = state;
        const labels = { idle: 'ready', listening: 'listening', thinking: 'thinking', speaking: 'speaking' };
        stateLabel.textContent = text(labels[state] || 'ready');
        document.getElementById('mia-orb-icon').textContent = state === 'listening' ? '🎙' : state === 'thinking' ? '◌' : state === 'speaking' ? '♫' : '✦';
    }

    function showFallback(message, showSignIn = false, showEmergency = false) {
        fallback.replaceChildren();
        fallback.append(document.createTextNode(message));
        if (showSignIn) {
            const link = document.createElement('a');
            link.href = '/test';
            link.textContent = text('loginLink');
            link.style.cssText = 'color:#67e8f9;text-decoration:underline;font-weight:700;margin-left:4px';
            fallback.append(link);
        }
        if (showEmergency) {
            const callLink = document.createElement('a');
            callLink.href = 'tel:1930';
            callLink.textContent = text('call');
            callLink.style.cssText = 'display:inline-block;color:#fecdd3;text-decoration:underline;font-weight:700;margin-left:8px';
            fallback.append(callLink);
        }
        fallback.hidden = false;
    }

    function updateLanguage() {
        document.documentElement.lang = language;
        document.getElementById('mia-title').textContent = text('title');
        document.getElementById('mia-tooltip').textContent = text('tooltip');
        launcher.setAttribute('aria-label', text('launcher'));
        document.getElementById('mia-close').setAttribute('aria-label', text('close'));
        document.getElementById('mia-intro').textContent = text('intro');
        input.placeholder = text('placeholder');
        sendButton.textContent = busy ? text('analyzing') : text('analyze');
        micButton.setAttribute('aria-label', text('mic'));
        micButton.title = text('mic');
        document.getElementById('mia-stop-title').textContent = text('stopTitle');
        document.getElementById('mia-call-1930').textContent = text('call');
        document.querySelector('.mia-call-chip').textContent = text('call');
        chips.forEach((chip) => { chip.textContent = text(chip.dataset.action); });
        if (!result.hidden) renderStopProtocol();
        setState(root.dataset.state || 'idle');
    }

    function renderStopProtocol() {
        const list = document.getElementById('mia-stop-list');
        list.replaceChildren();
        text('stop').forEach((item) => {
            const li = document.createElement('li');
            li.textContent = item;
            list.append(li);
        });
    }

    function openPanel() {
        panel.hidden = false;
        panel.setAttribute('aria-hidden', 'false');
        launcher.setAttribute('aria-expanded', 'true');
        input.focus();
    }

    function closePanel() {
        panel.hidden = true;
        panel.setAttribute('aria-hidden', 'true');
        launcher.setAttribute('aria-expanded', 'false');
        stopVoice();
        if ('speechSynthesis' in window) window.speechSynthesis.cancel();
        setState('idle');
        launcher.focus();
    }

    function stopVoice() {
        if (recognition) {
            const active = recognition;
            recognition = null;
            try { active.abort(); } catch (_) { /* Recognition may have ended already. */ }
        }
    }

    function renderResult(data) {
        const risk = typeof data.risk_level === 'string' ? data.risk_level : text('noRisk');
        document.getElementById('mia-risk').textContent = `${text('risk')}: ${risk}`;
        const colors = { Critical: '#fb4562', High: '#fb4562', Medium: '#fbbf24', Low: '#34d399' };
        const riskColor = colors[risk] || '#22d3ee';
        document.getElementById('mia-risk').style.color = riskColor;
        result.style.borderLeftColor = riskColor;
        document.getElementById('mia-explanation').textContent = typeof data.explanation === 'string' && data.explanation ? data.explanation : text('noExplanation');
        renderStopProtocol();
        result.hidden = false;
        fallback.hidden = true;
        const answerText = typeof data.explanation === 'string' ? data.explanation : text('noExplanation');
        answer.textContent = answerText;
        speak(answerText);
    }

    function speak(message) {
        if (!('speechSynthesis' in window) || !('SpeechSynthesisUtterance' in window)) {
            setState('idle');
            return;
        }
        window.speechSynthesis.cancel();
        currentUtterance = new SpeechSynthesisUtterance(message);
        currentUtterance.lang = language === 'hi' ? 'hi-IN' : 'en-IN';
        currentUtterance.onstart = () => setState('speaking');
        currentUtterance.onend = () => { currentUtterance = null; setState('idle'); };
        currentUtterance.onerror = () => { currentUtterance = null; setState('idle'); };
        setState('speaking');
        try { window.speechSynthesis.speak(currentUtterance); }
        catch (_) { currentUtterance = null; setState('idle'); }
    }

    async function analyze(message) {
        const value = (message ?? input.value).trim();
        if (!value || busy) {
            if (!value) showFallback(text('empty'));
            return;
        }
        openPanel();
        stopVoice();
        if ('speechSynthesis' in window) window.speechSynthesis.cancel();
        busy = true;
        sendButton.disabled = true;
        micButton.disabled = true;
        sendButton.textContent = text('analyzing');
        result.hidden = true;
        fallback.hidden = true;
        answer.textContent = value;
        setState('thinking');

        const token = localStorage.getItem('cyberfit_token');
        if (!token) {
            showFallback(text('login'), true);
            setState('idle');
            busy = false;
            sendButton.disabled = false;
            micButton.disabled = false;
            sendButton.textContent = text('analyze');
            return;
        }

        try {
            const response = await fetch('/api/triage/analyze', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${token}` },
                body: JSON.stringify({ text: value })
            });
            const data = await response.json().catch(() => ({}));
            if (response.status === 401 || response.status === 403) {
                showFallback(text('login'), true);
                setState('idle');
            } else if (!response.ok) {
                showFallback(data.error || text('genericError'), false, true);
                setState('idle');
            } else {
                renderResult(data);
            }
        } catch (_) {
            showFallback(text('network'), false, true);
            setState('idle');
        } finally {
            busy = false;
            sendButton.disabled = false;
            micButton.disabled = false;
            sendButton.textContent = text('analyze');
        }
    }

    function startVoice() {
        openPanel();
        if (busy) return;
        stopVoice();
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        if (!SpeechRecognition) {
            showFallback(text('unsupported'));
            setState('idle');
            input.focus();
            return;
        }
        const activeRecognition = new SpeechRecognition();
        recognition = activeRecognition;
        activeRecognition.lang = language === 'hi' ? 'hi-IN' : 'en-IN';
        activeRecognition.interimResults = false;
        activeRecognition.maxAlternatives = 1;
        activeRecognition.onresult = (event) => {
            const spoken = event.results?.[0]?.[0]?.transcript || '';
            recognition = null;
            if (spoken.trim()) {
                input.value = spoken;
                analyze(spoken);
            } else {
                showFallback(text('voiceError'));
                setState('idle');
            }
        };
        activeRecognition.onerror = (event) => {
            if (recognition !== activeRecognition) return;
            recognition = null;
            showFallback(event.error === 'not-allowed' || event.error === 'service-not-allowed' || event.error === 'audio-capture' ? text('denied') : text('voiceError'));
            setState('idle');
            input.focus();
        };
        activeRecognition.onend = () => {
            if (recognition === activeRecognition) {
                recognition = null;
                if (root.dataset.state === 'listening') setState('idle');
            }
        };
        fallback.hidden = true;
        answer.textContent = language === 'hi' ? 'सुन रहा हूँ…' : 'Listening…';
        setState('listening');
        try { activeRecognition.start(); }
        catch (_) {
            recognition = null;
            showFallback(text('voiceError'));
            setState('idle');
            input.focus();
        }
    }

    launcher.addEventListener('click', () => panel.hidden ? openPanel() : closePanel());
    document.getElementById('mia-close').addEventListener('click', closePanel);
    form.addEventListener('submit', (event) => { event.preventDefault(); analyze(); });
    micButton.addEventListener('click', startVoice);
    chips.forEach((chip) => chip.addEventListener('click', () => analyze(text(`${chip.dataset.action}Text`))));
    document.addEventListener('keydown', (event) => {
        if (event.key === 'Escape' && !panel.hidden) closePanel();
    });

    updateLanguage();
    answer.textContent = text('greeting');
    root.dataset.state = 'idle';
    document.getElementById('mia-call-1930').textContent = text('callLabel');
})();
