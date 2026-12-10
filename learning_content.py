LEARNING_MODULES = {
    'phishing': {
        'beginner': {
            'en': {
                'title': '🎣 Phishing: Sender & Link Verification',
                'intro': 'Phishing is a form of social engineering where attackers impersonate legitimate entities to steal sensitive credentials.',
                'image': 'phishing_real.jpg',
                'points': [
                    'Verify the Sender ID: Legitimate banks use official alphanumeric IDs (e.g., HDFCBK). Messages from random 10-digit mobile numbers claiming to be your bank are highly suspicious.',
                    'Recognize Urgency Tactics: Threatening language (e.g., "Account blocked in 24 hours") is designed to bypass rational thinking and force immediate, unverified action.',
                    'Avoid Unverified Links: Never click URLs received via SMS. Navigate directly to the official banking application or website to check for notifications.'
                ]
            },
            'hi': {
                'title': '🎣 फिशिंग: प्रेषक और लिंक सत्यापन',
                'intro': 'फिशिंग एक सोशल इंजीनियरिंग हमला है जहां जालसाज संवेदनशील जानकारी चुराने के लिए वैध संस्थाओं का रूप धारण करते हैं।',
                'image': 'phishing_real.jpg',
                'points': [
                    'प्रेषक आईडी (Sender ID) सत्यापित करें: वैध बैंक आधिकारिक अल्फ़ान्यूमेरिक आईडी (जैसे HDFCBK) का उपयोग करते हैं। रैंडम 10-अंकों के नंबरों से आने वाले बैंक के दावे संदिग्ध हैं।',
                    'तात्कालिकता (Urgency) की पहचान करें: धमकी भरी भाषा (जैसे "24 घंटे में खाता ब्लॉक") का उद्देश्य आपकी तर्कशक्ति को बायपास करना और बिना सोचे-समझे कार्रवाई करवाना है।',
                    'असत्यापित लिंक से बचें: एसएमएस में आए यूआरएल पर कभी क्लिक न करें। सूचनाओं की जांच के लिए सीधे आधिकारिक बैंकिंग ऐप या वेबसाइट पर जाएं।'
                ]
            }
        },
        'intermediate': {
            'en': {
                'title': '🎣 Advanced Phishing: Domain Spoofing',
                'intro': 'Attackers use lookalike domains and cloned interfaces to bypass basic visual checks.',
                'image': 'phishing_real.jpg',
                'points': [
                    'Examine the Domain: Attackers register deceptive domains. "hdfcbank.com" is authentic; "hdfcbank-secure.com" is a malicious clone.',
                    'Hover to Reveal: On desktop, hover over hyperlinks to view the actual destination URL in the browser status bar before clicking.',
                    'Analyze the Salutation: Legitimate organizations personalize communications (e.g., "Dear Rajesh"). Generic greetings like "Dear Customer" indicate mass phishing campaigns.'
                ]
            },
            'hi': {
                'title': '🎣 एडवांस्ड फिशिंग: डोमेन स्पूफिंग',
                'intro': 'हमलावर बेसिक दृश्य जांच को बायपास करने के लिए मिलते-जुलते डोमेन और क्लोन इंटरफेस का उपयोग करते हैं।',
                'image': 'phishing_real.jpg',
                'points': [
                    'डोमेन की जांच करें: हमलावर भ्रामक डोमेन पंजीकृत करते हैं। "hdfcbank.com" प्रामाणिक है; "hdfcbank-secure.com" एक दुर्भावनापूर्ण क्लोन है।',
                    'हॉवर करके देखें: डेस्कटॉप पर, क्लिक करने से पहले ब्राउज़र स्टेटस बार में वास्तविक गंतव्य URL देखने के लिए हाइपरलिंक पर हॉवर करें।',
                    'अभिवादन का विश्लेषण करें: वैध संगठन संचार को व्यक्तिगत बनाते हैं (जैसे "प्रिय राजेश")। "प्रिय ग्राहक" जैसे सामान्य अभिवादन बड़े पैमाने पर फिशिंग का संकेत देते हैं।'
                ]
            }
        },
        'advanced': {
            'en': {
                'title': '🎣 Spear Phishing & Social Engineering',
                'intro': 'Targeted attacks leveraging OSINT (Open Source Intelligence) to build extreme trust.',
                'image': 'phishing_real.jpg',
                'points': [
                    'Spear Phishing Context: Emails may reference real colleagues or ongoing projects. Always verify unusual requests via an independent communication channel (e.g., a direct phone call).',
                    'Email Header Analysis: Inspect the "Reply-To" address. Attackers spoof the "From" field, but replies will route to their malicious inbox.',
                    'Zero-Trust Mindset: Even if an email appears 100% authentic, if it requests credentials or financial transfers, verify the request through established organizational protocols.'
                ]
            },
            'hi': {
                'title': '🎣 स्पीयर फिशिंग और सोशल इंजीनियरिंग',
                'intro': 'अत्यधिक विश्वास बनाने के लिए OSINT (ओपन सोर्स इंटेलिजेंस) का लाभ उठाने वाले लक्षित हमले।',
                'image': 'phishing_real.jpg',
                'points': [
                    'स्पीयर फिशिंग संदर्भ: ईमेल में वास्तविक सहकर्मियों या चल रही परियोजनाओं का उल्लेख हो सकता है। असामान्य अनुरोधों को हमेशा एक स्वतंत्र संचार चैनल (जैसे सीधे फोन कॉल) के माध्यम से सत्यापित करें।',
                    'ईमेल हेडर विश्लेषण: "Reply-To" पते का निरीक्षण करें। हमलावर "From" फ़ील्ड को स्पूफ करते हैं, लेकिन जवाब उनके दुर्भावनापूर्ण इनबॉक्स में जाएंगे।',
                    'जीरो-ट्रस्ट माइंडसेट: भले ही ईमेल 100% प्रामाणिक लगे, अगर यह क्रेडेंशियल या वित्तीय हस्तांतरण का अनुरोध करता है, तो स्थापित संगठनात्मक प्रोटोकॉल के माध्यम से सत्यापित करें।'
                ]
            }
        }
    },
    'digital_arrest': {
        'beginner': {
            'en': {
                'title': '🚨 Digital Arrest: The Legal Reality',
                'intro': 'A coercive scam where fraudsters impersonate law enforcement to extort money via video calls.',
                'image': 'arrest_real.jpg',
                'points': [
                    'No Video Arrests: Law enforcement agencies do not conduct arrests or interrogations via WhatsApp or Skype video calls.',
                    'Financial Extortion: Scammers demand "clearance fees" or "verification funds." Government agencies never demand money to prove innocence.',
                    'Immediate Action: Do not panic. Terminate the call immediately and report the incident to the national cybercrime helpline (1930).'
                ]
            },
            'hi': {
                'title': '🚨 डिजिटल अरेस्ट: कानूनी वास्तविकता',
                'intro': 'एक जबरन वसूली वाला घोटाला जहां जालसाज वीडियो कॉल के माध्यम से पैसे ऐंठने के लिए कानून प्रवर्तन का रूप धारण करते हैं।',
                'image': 'arrest_real.jpg',
                'points': [
                    'वीडियो पर गिरफ्तारी नहीं: कानून प्रवर्तन एजेंसियां व्हाट्सएप या स्काइप वीडियो कॉल के माध्यम से गिरफ्तारी या पूछताछ नहीं करती हैं।',
                    'वित्तीय जबरन वसूली: जालसाज "क्लीयरेंस फीस" या "सत्यापन धन" की मांग करते हैं। सरकारी एजेंसियां बेगुनाही साबित करने के लिए कभी पैसे नहीं मांगतीं।',
                    'तत्काल कार्रवाई: घबराएं नहीं। तुरंत कॉल समाप्त करें और राष्ट्रीय साइबर अपराध हेल्पलाइन (1930) पर घटना की रिपोर्ट करें।'
                ]
            }
        },
        'intermediate': {
            'en': {
                'title': '🚨 Anatomy of a Digital Arrest',
                'intro': 'Understanding the psychological manipulation and isolation tactics used by attackers.',
                'image': 'arrest_real.jpg',
                'points': [
                    'The Isolation Tactic: Scammers demand strict confidentiality, claiming the case is "top secret." This prevents victims from seeking rational advice from family or legal counsel.',
                    'Forged Documentation: Attackers send fake arrest warrants or notices bearing forged government seals to establish false authority.',
                    'The Verification Trap: Victims are coerced into transferring funds to "RBI secure accounts." Note: The RBI does not hold personal funds for verification.'
                ]
            },
            'hi': {
                'title': '🚨 डिजिटल अरेस्ट की शारीरिक रचना',
                'intro': 'हमलावरों द्वारा उपयोग की जाने वाली मनोवैज्ञानिक हेराफेरी और अलगाव की रणनीति को समझना।',
                'image': 'arrest_real.jpg',
                'points': [
                    'अलगाव की रणनीति: जालसाज सख्त गोपनीयता की मांग करते हैं, यह दावा करते हुए कि मामला "टॉप सीक्रेट" है। यह पीड़ितों को परिवार या कानूनी सलाहकार से तर्कसंगत सलाह लेने से रोकता है।',
                    'जाली दस्तावेज: झूठी सत्ता स्थापित करने के लिए हमलावर जाली सरकारी मुहरों वाले फर्जी गिरफ्तारी वारंट या नोटिस भेजते हैं।',
                    'सत्यापन का जाल: पीड़ितों को "आरबीआई सुरक्षित खातों" में धन हस्तांतरित करने के लिए मजबूर किया जाता है। ध्यान दें: आरबीआई सत्यापन के लिए व्यक्तिगत धन नहीं रखता है।'
                ]
            }
        },
        'advanced': {
            'en': {
                'title': '🚨 Psychological Defense & Deepfakes',
                'intro': 'Counter-strategies for high-pressure interrogation and AI-generated impersonations.',
                'image': 'arrest_real.jpg',
                'points': [
                    'Refuse the Script: Interrupt the attacker. Demand their official department ID and state clearly that you are contacting your legal representative.',
                    'Deepfake & Voice Cloning: Advanced attackers use AI to mimic relatives or officials. Establish a "family safe word" to verify identities during distress calls.',
                    'Legal Protocol: Indian law enforcement operates through formal, written notices and physical summons—never through unverified digital channels.'
                ]
            },
            'hi': {
                'title': '🚨 मनोवैज्ञानिक बचाव और डीपफेक',
                'intro': 'उच्च दबाव वाली पूछताछ और एआई-जनित प्रतिरूपण के लिए जवाबी रणनीतियाँ।',
                'image': 'arrest_real.jpg',
                'points': [
                    'स्क्रिप्ट को मना करें: हमलावर को टोकें। उनकी आधिकारिक विभागीय आईडी की मांग करें और स्पष्ट रूप से बताएं कि आप अपने कानूनी प्रतिनिधि से संपर्क कर रहे हैं।',
                    'डीपफेक और वॉयस क्लोनिंग: उन्नत हमलावर रिश्तेदारों या अधिकारियों की नकल करने के लिए एआई का उपयोग करते हैं। संकट कॉल के दौरान पहचान सत्यापित करने के लिए "पारिवारिक सेफ वर्ड" स्थापित करें।',
                    'कानूनी प्रोटोकॉल: भारतीय कानून प्रवर्तन औपचारिक, लिखित नोटिस और भौतिक समन के माध्यम से काम करता है—कभी भी असत्यापित डिजिटल चैनलों के माध्यम से नहीं।'
                ]
            }
        }
    },
    'malicious_app': {
        'beginner': {
            'en': {
                'title': '📱 Safe App Installation',
                'intro': 'Malicious applications are used to exfiltrate data, intercept OTPs, and compromise devices.',
                'image': 'malware_real.jpg',
                'points': [
                    'Official Repositories Only: Restrict downloads to the Google Play Store or Apple App Store. Avoid sideloading APK files from WhatsApp or unverified websites.',
                    'Evaluate Permissions: Deny excessive permissions. A simple utility app (e.g., a calculator) requesting SMS or Contact access is a red flag.',
                    'Beware of "Free" Premium Services: Offers for free access to paid services (e.g., "Free Netflix APK") are almost always malware distribution vectors.'
                ]
            },
            'hi': {
                'title': '📱 सुरक्षित ऐप इंस्टॉलेशन',
                'intro': 'दुर्भावनापूर्ण एप्लिकेशन का उपयोग डेटा चुराने, ओटीपी को इंटरसेप्ट करने और उपकरणों से समझौता करने के लिए किया जाता है।',
                'image': 'malware_real.jpg',
                'points': [
                    'केवल आधिकारिक रिपॉजिटरी: डाउनलोड को Google Play Store या Apple App Store तक सीमित रखें। व्हाट्सएप या असत्यापित वेबसाइटों से APK फाइलों को साइडलोड करने से बचें।',
                    'अनुमतियों का मूल्यांकन करें: अत्यधिक अनुमतियों को अस्वीकार करें। एक साधारण उपयोगिता ऐप (जैसे कैलकुलेटर) द्वारा SMS या संपर्क एक्सेस का अनुरोध करना एक चेतावनी संकेत है।',
                    '"मुफ्त" प्रीमियम सेवाओं से सावधान रहें: सशुल्क सेवाओं (जैसे "फ्री नेटफ्लिक्स APK") तक मुफ्त पहुंच के ऑफर लगभग हमेशा मैलवेयर वितरण के साधन होते हैं।'
                ]
            }
        },
        'intermediate': {
            'en': {
                'title': '📱 Permission Auditing',
                'intro': 'Analyzing application requests to identify potential spyware and banking trojans.',
                'image': 'malware_real.jpg',
                'points': [
                    'SMS & Call Logs: Very few legitimate apps require this. Malware uses it to intercept OTPs for financial fraud.',
                    'Accessibility Services: This is the highest-risk permission. It allows apps to read the screen, log keystrokes, and simulate clicks. Grant it only to verified assistive tools.',
                    'Device Administration: Apps requesting device admin rights can lock your screen, wipe data, or prevent uninstallation.'
                ]
            },
            'hi': {
                'title': '📱 अनुमति (Permission) ऑडिटिंग',
                'intro': 'संभावित स्पाइवेयर और बैंकिंग ट्रोजन की पहचान करने के लिए एप्लिकेशन अनुरोधों का विश्लेषण करना।',
                'image': 'malware_real.jpg',
                'points': [
                    'SMS और कॉल लॉग: बहुत कम वैध ऐप्स को इसकी आवश्यकता होती है। मैलवेयर इसका उपयोग वित्तीय धोखाधड़ी के लिए ओटीपी को इंटरसेप्ट करने के लिए करता है।',
                    'एक्सेसिबिलिटी सर्विसेज: यह उच्चतम जोखिम वाली अनुमति है। यह ऐप्स को स्क्रीन पढ़ने, कीस्ट्रोक लॉग करने और क्लिक सिम्युलेट करने की अनुमति देता है। इसे केवल सत्यापित सहायक टूल को दें।',
                    'डिवाइस एडमिनिस्ट्रेशन: डिवाइस एडमिन अधिकारों का अनुरोध करने वाले ऐप्स आपकी स्क्रीन लॉक कर सकते हैं, डेटा मिटा सकते हैं, या अनइंस्टॉलेशन को रोक सकते हैं।'
                ]
            }
        },
        'advanced': {
            'en': {
                'title': '📱 Malware Mechanics & Sideloading',
                'intro': 'How advanced Android malware compromises devices and bypasses security controls.',
                'image': 'malware_real.jpg',
                'points': [
                    'Overlay Attacks: Malware uses "Draw over other apps" to overlay a fake login screen over your legitimate banking app to harvest credentials.',
                    'Sideloading Risks: APKs from outside the Play Store bypass Google Play Protect, often containing hidden droppers or ransomware.',
                    'Isolation: If you must test an untrusted APK, execute it within a secure sandbox (like Samsung Secure Folder) or a secondary emulator, never on your primary device.'
                ]
            },
            'hi': {
                'title': '📱 मैलवेयर मैकेनिक्स और साइडलोडिंग',
                'intro': 'उन्नत एंड्रॉइड मैलवेयर उपकरणों से कैसे समझौता करता है और सुरक्षा नियंत्रणों को कैसे बायपास करता है।',
                'image': 'malware_real.jpg',
                'points': [
                    'ओवरले हमले: मैलवेयर क्रेडेंशियल हार्वेस्ट करने के लिए आपके वैध बैंकिंग ऐप के ऊपर एक नकली लॉगिन स्क्रीन ओवरले करने के लिए "Draw over other apps" का उपयोग करता है।',
                    'साइडलोडिंग जोखिम: Play Store के बाहर से APK Google Play Protect को बायपास करते हैं, जिनमें अक्सर छिपे हुए ड्रॉपर या रैनसमवेयर होते हैं।',
                    'अलगाव: यदि आपको किसी अविश्वसनीय APK का परीक्षण करना है, तो इसे सुरक्षित सैंडबॉक्स (जैसे Samsung Secure Folder) या द्वितीयक एमुलेटर के भीतर चलाएं, कभी भी अपने प्राथमिक डिवाइस पर नहीं।'
                ]
            }
        }
    },
    'mule_account': {
        'beginner': {
            'en': {
                'title': '💰 What is a Mule Account? (Beginner)',
                'intro': 'A Mule Account is a bank account used by criminals to hide stolen money.',
                'image': 'mule_card.jpg',
                'points': [
                    'The Trap: Scammers offer "Work From Home" jobs where you just receive money and transfer it to someone else.',
                    'Easy Money: They will offer you a commission (e.g., ₹2,000) for every transfer. This is illegal.',
                    'The Consequence: If you rent out your bank account, the police will freeze it and arrest you for money laundering.'
                ]
            },
            'hi': {
                'title': '💰 म्यूल अकाउंट क्या है? (बुनियादी बातें)',
                'intro': 'म्यूल अकाउंट एक बैंक खाता है जिसका इस्तेमाल अपराधी चोरी के पैसे छिपाने के लिए करते हैं।',
                'image': 'mule_card.jpg',
                'points': [
                    'जाल: जालसाज "वर्क फ्रॉम होम" नौकरी का ऑफर देते हैं जहां आपको बस पैसे प्राप्त करके किसी और को ट्रांसफर करने होते हैं।',
                    'आसान पैसा: वे आपको हर ट्रांसफर के लिए कमीशन (जैसे ₹2,000) देंगे। यह अवैध है।',
                    'परिणाम: यदि आप अपना बैंक खाता किराए पर देते हैं, तो पुलिस उसे फ्रीज कर देगी और आपको मनी लॉन्ड्रिंग के आरोप में गिरफ्तार कर लेगी।'
                ]
            }
        },
        'intermediate': {
            'en': {
                'title': '💰 The "Friend" Trap (Intermediate)',
                'intro': 'Scammers often use compromised WhatsApp accounts of your friends to ask for this favor.',
                'image': 'mule_card.jpg',
                'points': [
                    'The Borrowed Account: A "friend" asks to borrow your account for a client payment because their account is blocked.',
                    'The Red Flag: They ask you to withdraw the cash and give it to an "associate" or "delivery boy".',
                    'The Law: Under the PMLA (Prevention of Money Laundering Act), even if you didn\'t know the money was stolen, you are legally liable.'
                ]
            },
            'hi': {
                'title': '💰 दोस्ती का जाल (इंटरमीडिएट)',
                'intro': 'जालसाज अक्सर आपके दोस्तों के हैक किए गए व्हाट्सएप अकाउंट का इस्तेमाल करके यह एहसान मांगते हैं।',
                'image': 'mule_card.jpg',
                'points': [
                    'उधार लिया गया खाता: एक "दोस्त" क्लाइंट के भुगतान के लिए आपका खाता उधार मांगता है क्योंकि उसका खाता ब्लॉक है।',
                    'खतरे का संकेत: वे आपसे कैश निकालकर किसी "सहयोगी" या "डिलीवरी बॉय" को देने के लिए कहते हैं।',
                    'कानून: PMLA के तहत, भले ही आपको नहीं पता था कि पैसा चोरी का है, आप कानूनी रूप से जिम्मेदार हैं।'
                ]
            }
        },
        'advanced': {
            'en': {
                'title': '💰 The Merchant Exploit (Advanced)',
                'intro': 'How scammers use "overpayment" scams to turn business owners into mules.',
                'image': 'mule_card.jpg',
                'points': [
                    'The Overpayment Scam: A scammer "accidentally" transfers too much money to your merchant account and asks you to refund the difference to a different account.',
                    'The Reversal: The original transfer was made using stolen funds. The bank will reverse it, and you lose the money you "refunded".',
                    'The Freeze: Your merchant account gets flagged for fraud, ruining your business credit score.'
                ]
            },
            'hi': {
                'title': '💰 मर्चेंट एक्सप्लॉइट (एडवांस्ड)',
                'intro': 'जालसाज "ओवरपेमेंट" घोटालों का उपयोग करके व्यवसायियों को म्यूल में कैसे बदलते हैं।',
                'image': 'mule_card.jpg',
                'points': [
                    'ओवरपेमेंट स्कैम: एक जालसाज "गलती से" आपके मर्चेंट खाते में अधिक पैसे ट्रांसफर कर देता है और आपसे बाकी पैसे किसी और खाते में वापस करने के लिए कहता है।',
                    'रिवर्सल: मूल ट्रांसफर चोरी के धन का उपयोग करके किया गया था। बैंक इसे वापस ले लेगा, और आप "वापस किए गए" पैसे खो देंगे।',
                    'फ्रीज: आपका मर्चेंट अकाउंट धोखाधड़ी के लिए फ्लैग हो जाता है, जिससे आपका बिजनेस क्रेडिट स्कोर खराब हो जाता है।'
                ]
            }
        }
    }
}