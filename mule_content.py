MULE_SCENARIO = {
    'beginner': {
        'en': {
            'title': 'The "Work From Home" Trap',
            'intro': 'You receive a WhatsApp message from an unknown number offering an easy job.',
            'chat': [
                {
                    'sender': 'scammer',
                    'text': 'Hello! We are hiring for a part-time Work From Home job. No experience needed.',
                    'choices': [
                        {'text': 'What is the job?', 'is_correct': True, 'next': 1},
                        {'text': 'Ignore the message.', 'is_correct': True, 'next': 99}
                    ]
                },
                {
                    'sender': 'scammer',
                    'text': 'You just need to receive payments from our clients in your bank account, withdraw the cash, and deposit it into another account. We will pay you ₹2,000 per transaction!',
                    'choices': [
                        {'text': 'Wow, easy money! Send me the details.', 'is_correct': False, 'feedback': '❌ DANGER: You just agreed to become a Mule. You are helping criminals launder money, which is a serious crime.', 'next': 99},
                        {'text': 'Why can\'t the company use their own bank account?', 'is_correct': True, 'next': 2}
                    ]
                },
                {
                    'sender': 'scammer',
                    'text': 'Our company is avoiding heavy taxes, so we use personal accounts. Don\'t worry, it is 100% safe and legal.',
                    'choices': [
                        {'text': 'Okay, I will do it.', 'is_correct': False, 'feedback': '❌ DANGER: You have been arrested as a Mule. The police froze your account.', 'next': 99},
                        {'text': 'No, this sounds like money laundering. I am blocking you.', 'is_correct': True, 'feedback': '✅ EXCELLENT! You avoided the trap. Real companies never use personal accounts for business.', 'next': 99}
                    ]
                }
            ]
        },
        'hi': {
            'title': 'वर्क फ्रॉम होम का जाल',
            'intro': 'आपको एक अनजान नंबर से व्हाट्सएप मैसेज आता है जिसमें आसान नौकरी का ऑफर दिया जाता है।',
            'chat': [
                {
                    'sender': 'scammer',
                    'text': 'नमस्ते! हम पार्ट-टाइम वर्क फ्रॉम होम नौकरी के लिए हायर कर रहे हैं। किसी अनुभव की जरूरत नहीं है।',
                    'choices': [
                        {'text': 'काम क्या है?', 'is_correct': True, 'next': 1},
                        {'text': 'मैसेज को नजरअंदाज करें।', 'is_correct': True, 'next': 99}
                    ]
                },
                {
                    'sender': 'scammer',
                    'text': 'आपको बस अपने बैंक खाते में हमारे क्लाइंट्स से पैसे रिसीव करने हैं, कैश निकालना है और दूसरे खाते में जमा करना है। हम आपको प्रति ट्रांजैक्शन ₹2,000 देंगे!',
                    'choices': [
                        {'text': 'वाह, आसान पैसा! मुझे डिटेल्स भेजें।', 'is_correct': False, 'feedback': '❌ खतरा: आपने म्यूल बनना स्वीकार कर लिया है। आप अपराधियों को पैसे लॉन्डर करने में मदद कर रहे हैं।', 'next': 99},
                        {'text': 'कंपनी अपना खाता क्यों नहीं इस्तेमाल कर सकती?', 'is_correct': True, 'next': 2}
                    ]
                },
                {
                    'sender': 'scammer',
                    'text': 'हमारी कंपनी भारी टैक्स से बच रही है, इसलिए हम पर्सनल अकाउंट का इस्तेमाल करते हैं। चिंता न करें, यह 100% सुरक्षित है।',
                    'choices': [
                        {'text': 'ठीक है, मैं करूंगा।', 'is_correct': False, 'feedback': '❌ खतरा: आपको म्यूल के रूप में गिरफ्तार कर लिया गया है। पुलिस ने आपका खाता फ्रीज कर दिया है।', 'next': 99},
                        {'text': 'नहीं, यह मनी लॉन्ड्रिंग जैसा लग रहा है। मैं ब्लॉक कर रहा हूँ।', 'is_correct': True, 'feedback': '✅ बहुत बढ़िया! आपने जाल से बचाव किया।', 'next': 99}
                    ]
                }
            ]
        }
    },
    'intermediate': {
        'en': {
            'title': 'The "Friend in Need" Trap',
            'intro': 'An old friend messages you on WhatsApp asking for a small favour.',
            'chat': [
                {
                    'sender': 'friend',
                    'text': 'Hey buddy! I am in a bit of an emergency. I need to receive a payment from a client, but my bank account is temporarily blocked. Can I use yours just for today?',
                    'choices': [
                        {'text': 'Sure, what do I need to do?', 'is_correct': False, 'next': 1},
                        {'text': 'Why is your account blocked?', 'is_correct': True, 'next': 1}
                    ]
                },
                {
                    'sender': 'friend',
                    'text': 'It is just a KYC issue. The client will transfer ₹50,000 to your account. Just withdraw the cash and give it to my associate. I will give you ₹3,000 for the help!',
                    'choices': [
                        {'text': 'Okay, send the money.', 'is_correct': False, 'feedback': '❌ DANGER: This "friend" is using you as a Mule. The ₹50,000 is stolen from a scam victim.', 'next': 99},
                        {'text': 'No, I cannot share my bank account. You should ask a family member.', 'is_correct': True, 'next': 2}
                    ]
                },
                {
                    'sender': 'friend',
                    'text': 'Bro, please help me out. I am desperate. If you don\'t do this, I will lose the client.',
                    'choices': [
                        {'text': 'Fine, just this once.', 'is_correct': False, 'feedback': '❌ DANGER: You just committed money laundering. The police are at your door.', 'next': 99},
                        {'text': 'No, I am blocking you. Do not contact me again.', 'is_correct': True, 'feedback': '✅ GREAT! If a friend offers you money to use your account, their account is likely flagged for fraud. Protect yourself.', 'next': 99}
                    ]
                }
            ]
        },
        'hi': {
            'title': 'दोस्ती का जाल',
            'intro': 'आपका एक पुराना दोस्त व्हाट्सएप पर मदद मांगता है।',
            'chat': [
                {
                    'sender': 'friend',
                    'text': 'यार! मैं एक इमरजेंसी में हूँ। मुझे क्लाइंट से पेमेंट रिसीव करनी है, लेकिन मेरा बैंक अकाउंट अस्थायी रूप से ब्लॉक है। क्या मैं आज तुम्हारा इस्तेमाल कर सकता हूँ?',
                    'choices': [
                        {'text': 'हाँ, मुझे क्या करना होगा?', 'is_correct': False, 'next': 1},
                        {'text': 'तुम्हारा अकाउंट ब्लॉक क्यों है?', 'is_correct': True, 'next': 1}
                    ]
                },
                {
                    'sender': 'friend',
                    'text': 'बस KYC का इश्यू है। क्लाइंट तुम्हारे अकाउंट में ₹50,000 भेजेगा। तुम कैश निकालकर मेरे दोस्त को दे देना। मैं तुम्हें ₹3,000 दूंगा!',
                    'choices': [
                        {'text': 'ठीक है, पैसे भेजो।', 'is_correct': False, 'feedback': '❌ खतरा: यह "दोस्त" आपको म्यूल बना रहा है। ₹50,000 किसी स्कैम विक्टिम से चोरी हुए हैं।', 'next': 99},
                        {'text': 'नहीं, मैं अपना बैंक अकाउंट शेयर नहीं कर सकता।', 'is_correct': True, 'next': 2}
                    ]
                },
                {
                    'sender': 'friend',
                    'text': 'यार प्लीज मेरी मदद करो। अगर तुमने ऐसा नहीं किया तो मेरा क्लाइंट चला जाएगा।',
                    'choices': [
                        {'text': 'ठीक है, बस इस बार।', 'is_correct': False, 'feedback': '❌ खतरा: आपने अभी-अभी मनी लॉन्ड्रिंग की है। पुलिस आपके दरवाजे पर है।', 'next': 99},
                        {'text': 'नहीं, मैं तुम्हें ब्लॉक कर रहा हूँ।', 'is_correct': True, 'feedback': '✅ शानदार! अगर कोई दोस्त पैसे के लिए आपका खाता मांगता है, तो उसका खाता फ्रॉड के लिए फ्लैग हो सकता है।', 'next': 99}
                    ]
                }
            ]
        }
    },
    'advanced': {
        'en': {
            'title': 'The "Tax Evasion" Trap',
            'intro': 'You run a small online business. A new "client" wants to make a large payment.',
            'chat': [
                {
                    'sender': 'client',
                    'text': 'Hello, I want to buy 50 items from your store. But I am an NRI and my business account is in Dubai. I want to avoid Indian taxes. Can I transfer the money to your personal account instead?',
                    'choices': [
                        {'text': 'Yes, I accept bank transfers.', 'is_correct': False, 'next': 1},
                        {'text': 'No, I only accept payments through my official merchant gateway.', 'is_correct': True, 'next': 1}
                    ]
                },
                {
                    'sender': 'client',
                    'text': 'My merchant gateway is not working. Please send me your UPI ID. I will transfer ₹2,00,000. Just keep your ₹50,000 for the goods and wire the remaining ₹1,50,000 to my shipping agent.',
                    'choices': [
                        {'text': 'Okay, here is my UPI ID.', 'is_correct': False, 'feedback': '❌ DANGER: This is an "overpayment scam." The ₹2,00,000 is stolen money. When you send the ₹1,50,000 to the "agent", you become the Mule. The bank will reverse the stolen ₹2,00,000, and you lose your ₹1,50,000!', 'next': 99},
                        {'text': 'No, this violates standard business practices. I am cancelling the order.', 'is_correct': True, 'next': 2}
                    ]
                },
                {
                    'sender': 'client',
                    'text': 'You are losing a big client! Just do this one transaction for me. I will pay you a 10% commission on the extra amount.',
                    'choices': [
                        {'text': 'Okay, send the money.', 'is_correct': False, 'feedback': '❌ DANGER: Your merchant account is now frozen for cyber fraud. You are under investigation.', 'next': 99},
                        {'text': 'No, I will not risk my business for a suspicious transaction.', 'is_correct': True, 'feedback': '✅ PERFECT. Advanced scammers target business owners with fake overpayments to trick them into becoming Mules. Always stick to official gateways.', 'next': 99}
                    ]
                }
            ]
        },
        'hi': {
            'title': 'टैक्स चोरी का जाल',
            'intro': 'आप एक छोटा ऑनलाइन बिजनेस चलाते हैं। एक नया "क्लाइंट" बड़ा भुगतान करना चाहता है।',
            'chat': [
                {
                    'sender': 'client',
                    'text': 'नमस्ते, मैं आपकी दुकान से 50 आइटम खरीदना चाहता हूँ। लेकिन मैं एक NRI हूँ और मेरा बिजनेस अकाउंट दुबई में है। मैं भारतीय टैक्स से बचना चाहता हूँ। क्या मैं पैसे आपके पर्सनल अकाउंट में भेज सकता हूँ?',
                    'choices': [
                        {'text': 'हाँ, मैं बैंक ट्रांसफर स्वीकार करता हूँ।', 'is_correct': False, 'next': 1},
                        {'text': 'नहीं, मैं केवल अपने आधिकारिक मर्चेंट गेटवे से भुगतान स्वीकार करता हूँ।', 'is_correct': True, 'next': 1}
                    ]
                },
                {
                    'sender': 'client',
                    'text': 'मेरा मर्चेंट गेटवे काम नहीं कर रहा है। कृपया मुझे अपनी UPI ID भेजें। मैं ₹2,00,000 भेजूंगा। आप सामान के ₹50,000 रखें और बाकी ₹1,50,000 मेरे शिपिंग एजेंट को भेज दें।',
                    'choices': [
                        {'text': 'ठीक है, यह मेरी UPI ID है।', 'is_correct': False, 'feedback': '❌ खतरा: यह एक "ओवरपेमेंट स्कैम" है। ₹2,00,000 चोरी के पैसे हैं। जब आप ₹1,50,000 भेजते हैं, तो आप म्यूल बन जाते हैं।', 'next': 99},
                        {'text': 'नहीं, यह मानक व्यावसायिक प्रथाओं का उल्लंघन है। मैं ऑर्डर रद्द कर रहा हूँ।', 'is_correct': True, 'next': 2}
                    ]
                },
                {
                    'sender': 'client',
                    'text': 'आप एक बड़ा क्लाइंट खो रहे हैं! बस मेरे लिए यह एक ट्रांजैक्शन कर दें।',
                    'choices': [
                        {'text': 'ठीक है, पैसे भेजो।', 'is_correct': False, 'feedback': '❌ खतरा: आपका मर्चेंट अकाउंट साइबर फ्रॉड के लिए फ्रीज कर दिया गया है।', 'next': 99},
                        {'text': 'नहीं, मैं संदिग्ध लेनदेन के लिए अपना बिजनेस जोखिम में नहीं डालूंगा।', 'is_correct': True, 'feedback': '✅ बिल्कुल सही। एडवांस्ड जालसाज बिजनेस मालिकों को निशाना बनाते हैं।', 'next': 99}
                    ]
                }
            ]
        }
    }
}