import streamlit as st


st.set_page_config(
    page_title="CYBER DEFENSE DRILL: Phishing Simulation",
    page_icon="🛡️",
    layout="wide",
)

st.markdown("""
    <style>
        /* Base Page Adjustments */
        .stApp {
            background-color: #0b0f19;
            color: #c9d1d9;
            font-family: 'Courier New', Courier, monospace;
        }
        
        /* Headers & Branding */
        .main-header {
            background: linear-gradient(90deg, #0d1b2a 0%, #1b263b 100%);
            padding: 20px;
            border-left: 5px solid #00e5ff;
            border-bottom: 1px solid #30363d;
            border-radius: 4px;
            margin-bottom: 25px;
        }
        .main-title {
            color: #ffffff;
            font-size: 24px;
            font-weight: 800;
            letter-spacing: 1.5px;
            margin: 0;
        }
        .subtitle {
            color: #8b949e;
            font-size: 13px;
            margin-top: 5px;
        }
        
        /* Terminal Container Matrix */
        .terminal-container {
            background-color: #0d1117;
            border: 1px solid #30363d;
            border-radius: 6px;
            padding: 15px;
            margin-bottom: 20px;
        }
        .terminal-header {
            color: #58a6ff;
            font-size: 11px;
            text-transform: uppercase;
            letter-spacing: 2px;
            border-bottom: 1px solid #21262d;
            padding-bottom: 6px;
            margin-bottom: 12px;
        }
        
        /* Simulated Email Header Meta */
        .meta-label { color: #8b949e; display: inline-block; width: 80px; font-size: 13px; }
        .meta-value { color: #f0f6fc; font-weight: bold; font-size: 13px; }
        .meta-flagged-email { color: #ff7b72; font-family: monospace; background-color: rgba(248,81,73,0.1); padding: 2px 6px; border-radius: 3px; font-size: 12px; border: 1px solid rgba(248,81,73,0.2); }
        
        /* Simulated Email Body Content */
        .email-body {
            background-color: #161b22;
            border: 1px solid #21262d;
            padding: 20px;
            border-radius: 4px;
            font-size: 14px;
            line-height: 1.6;
            color: #e6edf3;
            white-space: pre-wrap;
        }
        
        /* Tactical Elements */
        .mock-btn {
            background-color: #1f6feb;
            color: white !important;
            padding: 8px 16px;
            border-radius: 4px;
            font-size: 12px;
            display: inline-block;
            margin-top: 15px;
            font-weight: bold;
            border: none;
        }
        .hover-bar {
            background-color: #0d1117;
            border: 1px dashed #30363d;
            padding: 10px;
            border-radius: 4px;
            margin-top: 15px;
            font-size: 12px;
        }
        .hover-url { color: #ffc069; font-weight: bold; }
        .safe-url { color: #56d364; font-weight: bold; }
        
        /* Alert Containers */
        .alert-box-phish {
            background-color: rgba(248,81,73,0.15);
            border: 1px solid #f85149;
            color: #ff7b72;
            padding: 15px;
            border-radius: 6px;
            margin-top: 15px;
        }
        .alert-box-safe {
            background-color: rgba(56,174,100,0.15);
            border: 1px solid #38ae64;
            color: #56d364;
            padding: 15px;
            border-radius: 6px;
            margin-top: 15px;
        }
    </style>
""", unsafe_allow_html=True)


SIMULATED_EMAILS = [
    {
        "id": 0,
        "type": "phishing",
        "tactic": "Urgent Account Suspension",
        "sender_name": "Netflix Security Team",
        "sender_email": "support@netflix-billing-update.com",
        "subject": "URGENT: Your subscription will be cancelled within 24 hours",
        "date": "Today, 10:24 AM",
        "body": "Dear Customer,\n\nWe were unable to process your monthly subscription payment with the card on file. As a result, your account access will be suspended within 24 hours unless your billing information is updated immediately.\n\nPlease click the secure link below to update your payment details and avoid service interruption:",
        "link_text": "Update Payment Details Now",
        "mock_url": "http://login.netflix-billing-update.com/secure/login",
        "red_flags": [
            "The sender email domain ('netflix-billing-update.com') is a spoof. Official Netflix communications use @netflix.com.",
            "Manufactured coercion tactics ('within 24 hours') designed to force rapid actions.",
            "Generic non-personalized greeting ('Dear Customer') instead of an account name."
        ],
        "explanation": "Legitimate services rarely impose extreme time thresholds via unverified links for basic billing updates."
    },
    {
        "id": 1,
        "type": "safe",
        "tactic": "Legitimate Internal Corporate Update",
        "sender_name": "HR Global Operations",
        "sender_email": "hr@company-internal.com",
        "subject": "Quarterly Performance Review Cycle Schedule",
        "date": "Yesterday, 4:15 PM",
        "body": "Hi Team,\n\nNext week marks the official start of our Q2 Performance Review Cycle. Please log into your internal employee dashboard to check your self-evaluation target timelines.\n\nYou can find the baseline checklists hosted directly on our internal Wiki node.",
        "link_text": "View Portal Guidelines (Internal Wiki)",
        "mock_url": "https://wiki.company-internal.com/hr/q2-reviews",
        "red_flags": [],
        "explanation": "This is a legitimate message. The domains line up properly with internal systems, it lacks generic panic hooks, and explicitly prompts interaction through internal single sign-on systems."
    },
    {
        "id": 2,
        "type": "phishing",
        "tactic": "Mismatched Domain / IT Scam",
        "sender_name": "IT Infrastructure Helpdesk",
        "sender_email": "admin-update@secure-login-portal.net",
        "subject": "ACTION REQUIRED: Security Upgrade and Password Synchronization",
        "date": "2 days ago",
        "body": "Hello Employee,\n\nOur infrastructure is transitioning to an updated global authentication standard this weekend. To ensure you do not lose access to your corporate accounts, you must sync credentials directly.\n\nFailure to perform verification operations prior to Friday will trigger an automatic enterprise infrastructure lockout.",
        "link_text": "Synchronize Your Credentials Here",
        "mock_url": "https://corporate-sso-auth.net/login/microsoft",
        "red_flags": [
            "The sender's core web domain ('secure-login-portal.net') fails to align with legitimate corporate IT properties.",
            "Generic multi-recipient greeting ('Hello Employee') without target specific resolution identity.",
            "Threats of complete structural exclusion (lockout) if immediate input isn't provided."
        ],
        "explanation": "Internal corporate IT divisions do not host authentication synchronization nodes using random, external global TLDs."
    }
]

if 'quiz_index' not in st.session_state:
    st.session_state.quiz_index = 0
if 'quiz_score' not in st.session_state:
    st.session_state.quiz_score = 0
if 'quiz_submitted' not in st.session_state:
    st.session_state.quiz_submitted = False

st.markdown("""
    <div class="main-header">
        <h1 class="main-title">⚡ CYBER COGNITIVE DRILL ENGINE</h1>
        <div class="subtitle">Phishing awareness, threat identification telemetry, and analysis modules.</div>
    </div>
""", unsafe_allow_html=True)

nav_mode = st.radio("SELECT MODE ENGINE", ["1. EMAIL INSPECTOR SANDBOX", "2. SPOT-THE-PHISH QUIZ"], horizontal=True)

st.write("---")


if nav_mode == "1. EMAIL INSPECTOR SANDBOX":
    st.sidebar.markdown("### [TARGET STREAM SELECTOR]")
    selected_idx = st.sidebar.selectbox(
        "Choose Email Payload to Dissect:",
        options=range(len(SIMULATED_EMAILS)),
        format_func=lambda x: f"Payload {x+1}: {SIMULATED_EMAILS[x]['tactic']}"
    )
    
    email_data = SIMULATED_EMAILS[selected_idx]
    
    st.markdown(f"""
        <div class="terminal-container">
            <div class="terminal-header">📡 LIVE TARGET MAIL STACK // PAYLOAD ID: 00{email_data['id']+1}</div>
            <div style="margin-bottom: 12px;">
                <div><span class="meta-label">FROM:</span><span class="meta-value">{email_data['sender_name']} </span><span class="meta-flagged-email">&lt;{email_data['sender_email']}&gt;</span></div>
                <div style="margin-top: 4px;"><span class="meta-label">SUBJECT:</span><span class="meta-value" style="color: #e6edf3;">{email_data['subject']}</span></div>
                <div style="margin-top: 4px;"><span class="meta-label">DATE:</span><span class="meta-value" style="color: #8b949e; font-size:11px;">{email_data['date']}</span></div>
            </div>
            <div class="email-body">
                {email_data['body']}
                <br/>
                <div class="mock-btn">{email_data['link_text']}</div>
                <div class="hover-bar">
                    <span style="color: #8b949e;">[🔍 CORE DESTINATION OVERLAY ON HOVER]:</span> 
                    <span class="{"hover-url" if email_data['type'] == 'phishing' else 'safe-url'}">{email_data['mock_url']}</span>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    if st.button("RUN MALWARE ANALYSIS & EXTRACT INDICATORS"):
        if email_data['type'] == 'phishing':
            st.markdown(f"""
                <div class="alert-box-phish">
                    <h4 style="margin: 0 0 10px 0; font-weight:bold;">⚠️ PHISHING ALERTS CONTEXTUALIZED</h4>
                    <ul style="margin: 0; padding-left: 20px; font-size: 13px;">
                        {"".join([f"<li style='margin-bottom: 5px;'>{flag}</li>" for flag in email_data['red_flags']])}
                    </ul>
                    <p style="margin: 10px 0 0 0; font-size: 12px; opacity: 0.8; font-style: italic;"><strong>Deep Analysis:</strong> {email_data['explanation']}</p>
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
                <div class="alert-box-safe">
                    <h4 style="margin: 0 0 5px 0; font-weight:bold;">✅ SIGNAL ANALYSIS VERIFIED SAFE</h4>
                    <p style="margin: 0; font-size: 13px;">{email_data['explanation']}</p>
                </div>
            """, unsafe_allow_html=True)


else:
    q_idx = st.session_state.quiz_index
    email_data = SIMULATED_EMAILS[q_idx]
    

    st.subheader(f"Evaluation Challenge {q_idx + 1} of {len(SIMULATED_EMAILS)}")
    st.info(f"Current Metrics Baseline: {st.session_state.quiz_score} / {len(SIMULATED_EMAILS)} Correct Answers")
    
  
    st.markdown(f"""
        <div class="terminal-container">
            <div class="terminal-header">🛡️ DRILL SIMULATION FRAME // ANALYZE HEADERS CAREFULLY</div>
            <div style="margin-bottom: 12px;">
                <div><span class="meta-label">FROM:</span><span class="meta-value">{email_data['sender_name']} &lt;{email_data['sender_email']}&gt;</span></div>
                <div style="margin-top: 4px;"><span class="meta-label">SUBJECT:</span><span class="meta-value">{email_data['subject']}</span></div>
            </div>
            <div class="email-body">
                {email_data['body']}
                <br/>
                <div class="hover-bar">
                    <span style="color: #8b949e;">[🔍 DESTINATION URL]:</span> <span style="color: #58a6ff; font-weight: bold;">{email_data['mock_url']}</span>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    if not st.session_state.quiz_submitted:
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔴 FLAG AS PHISHING ATTEMPT", use_container_width=True):
                st.session_state.quiz_submitted = True
                if email_data['type'] == 'phishing':
                    st.session_state.quiz_score += 1
                    st.session_state.answer_status = "correct"
                else:
                    st.session_state.answer_status = "incorrect"
                st.rerun()
                
        with col2:
            if st.button("🟢 APPROVE AS SECURE / LEGITIMATE", use_container_width=True):
                st.session_state.quiz_submitted = True
                if email_data['type'] == 'safe':
                    st.session_state.quiz_score += 1
                    st.session_state.answer_status = "correct"
                else:
                    st.session_state.answer_status = "incorrect"
                st.rerun()
                
    else:
        if st.session_state.answer_status == "correct":
            st.success("🎯 EVALUATION SUCCESSFUL: Your diagnosis alignment was structurally correct.")
        else:
            st.error("❌ THREAT DETECTION BYPASS: Your decision rule resulted in a misclassification.")
            
        st.markdown(f"**Structural Explanation:** {email_data['explanation']}")
        
        if email_data['type'] == 'phishing' and len(email_data['red_flags']) > 0:
            st.markdown("**Missed Structural Anomalies:**")
            for flag in email_data['red_flags']:
                st.markdown(f"- <span style='color:#ffbc42;'>{flag}</span>", unsafe_allow_html=True)
        
        if q_idx < len(SIMULATED_EMAILS) - 1:
            if st.button("Advance to Next System Log ➔"):
                st.session_state.quiz_index += 1
                st.session_state.quiz_submitted = False
                st.rerun()
        else:
            st.markdown("---")
            st.markdown(f"### Final Threat Evaluation Score: `{st.session_state.quiz_score} / {len(SIMULATED_EMAILS)}`")
            if st.button("🔄 Reset Simulator Matrices"):
                st.session_state.quiz_index = 0
                st.session_state.quiz_score = 0
                st.session_state.quiz_submitted = False
                st.rerun()