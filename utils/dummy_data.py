import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta
import uuid

fake = Faker()

def generate_campaigns(num_campaigns=3):
    campaigns = []
    campaign_templates = [
        {
            'name': 'Fitness Influencer Outreach',
            'goal': 'Book discovery calls with fitness brand CMOs to discuss influencer marketing partnerships',
            'companyInfo': 'FitLabs - Leading platform connecting fitness brands with top-tier fitness influencers',
            'targetAudience': 'Fitness brand CMOs and Marketing Directors',
            'messageTemplate': 'Hi {name}, noticed {company} is doing great things in the fitness space. We help brands like yours scale through influencer partnerships. Open to a quick chat?',
            'followupStrategy': 'Aggressive'
        },
        {
            'name': 'SaaS Product Demo Campaign',
            'goal': 'Schedule product demos for our project management tool with tech startups',
            'companyInfo': 'TaskFlow - AI-powered project management platform for high-growth startups',
            'targetAudience': 'Startup founders and product managers',
            'messageTemplate': 'Hey {name}, saw you are building {company}. We help teams like yours ship faster with AI-powered task management. Mind if I share a quick demo?',
            'followupStrategy': 'Moderate'
        },
        {
            'name': 'Recruitment Partnership',
            'goal': 'Connect with HR leaders to discuss our technical recruitment services',
            'companyInfo': 'TechRecruit Pro - Specialized in placing senior engineers at fast-growing companies',
            'targetAudience': 'HR Directors and Talent Acquisition Managers',
            'messageTemplate': 'Hi {name}, I help companies like {company} hire senior engineers 3x faster. Would love to explore if we can support your hiring goals.',
            'followupStrategy': 'Passive'
        }
    ]
    
    for i, template in enumerate(campaign_templates[:num_campaigns]):
        campaign = {
            'campaignId': str(uuid.uuid4())[:8],
            'name': template['name'],
            'goal': template['goal'],
            'companyInfo': template['companyInfo'],
            'targetAudience': template['targetAudience'],
            'messageTemplate': template['messageTemplate'],
            'followupStrategy': template['followupStrategy'],
            'status': random.choice(['Active', 'Active', 'Paused']),
            'createdAt': (datetime.now() - timedelta(days=random.randint(30, 90))).strftime('%Y-%m-%d'),
            'totalSent': random.randint(50, 200),
            'totalReplies': 0,
            'conversionRate': 0
        }
        campaigns.append(campaign)
    
    return pd.DataFrame(campaigns)

def generate_conversations(campaigns_df, num_conversations=50):
    conversations = []
    intents = ['hot_lead'] * 15 + ['interested'] * 13 + ['question'] * 10 + ['unclear'] * 7 + ['not_interested'] * 5
    sentiments = ['positive'] * 25 + ['neutral'] * 15 + ['negative'] * 10
    statuses = ['active'] * 20 + ['waiting'] * 15 + ['archived'] * 10 + ['completed'] * 5
    
    random.shuffle(intents)
    random.shuffle(sentiments)
    random.shuffle(statuses)
    
    for i in range(num_conversations):
        campaign = campaigns_df.sample(1).iloc[0]
        person_name = fake.name()
        company_name = fake.company()
        
        last_message_time = datetime.now() - timedelta(
            days=random.randint(0, 30),
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59)
        )
        
        total_messages = random.randint(2, 15)
        our_messages = total_messages // 2
        their_messages = total_messages - our_messages
        
        conversation = {
            'chatId': str(uuid.uuid4())[:8],
            'campaignId': campaign['campaignId'],
            'personName': person_name,
            'personLinkedIn': f'https://linkedin.com/in/{person_name.lower().replace(" ", "-")}',
            'lastMessageAt': last_message_time.strftime('%Y-%m-%d %H:%M:%S'),
            'lastMessageFrom': random.choice(['them', 'us']),
            'lastMessageText': fake.sentence(nb_words=random.randint(5, 15)),
            'conversationStatus': statuses[i % len(statuses)],
            'intent': intents[i % len(intents)],
            'sentiment': sentiments[i % len(sentiments)],
            'urgency': random.choice(['high', 'medium', 'low']),
            'priority': random.randint(1, 5),
            'totalMessages': total_messages,
            'ourMessages': our_messages,
            'theirMessages': their_messages,
            'aiConfidence': round(random.uniform(0.65, 0.98), 2),
            'needsFollowup': random.choice([True, False])
        }
        conversations.append(conversation)
    
    return pd.DataFrame(conversations)

def generate_messages(conversations_df):
    messages = []
    
    message_templates = {
        'hot_lead': [
            "This sounds exactly like what we need! When can we schedule a call?",
            "I'm very interested. Can you send over pricing and next steps?",
            "Perfect timing! We're actively looking for this solution.",
            "Let's set up a meeting. I'll bring our team.",
            "This aligns perfectly with our Q1 goals. Let's talk soon."
        ],
        'interested': [
            "Interesting, tell me more about how this works.",
            "Can you share some case studies or examples?",
            "This could be useful. What's your availability next week?",
            "I'd like to learn more. Send me some details?",
            "Sounds promising. What does the onboarding process look like?"
        ],
        'question': [
            "How does your pricing compare to competitors?",
            "What integrations do you support?",
            "Do you offer a free trial?",
            "How long does implementation typically take?",
            "What kind of support do you provide?"
        ],
        'unclear': [
            "Not sure I understand. Can you clarify?",
            "Maybe, but I need to think about it.",
            "Let me get back to you on this.",
            "Hmm, interesting but not sure if it fits.",
            "I'll need to discuss with my team first."
        ],
        'not_interested': [
            "Thanks but we're all set for now.",
            "Not interested at the moment.",
            "We already have a solution in place.",
            "Not the right time for us.",
            "I'll pass, thanks."
        ]
    }
    
    our_templates = [
        "Hi {name}, I noticed {company} is doing great work. Would love to connect!",
        "Thanks for connecting! Quick question - are you currently looking for solutions in this space?",
        "Great to hear! Let me share some details...",
        "I'd love to schedule a quick 15-min call. Does Tuesday work?",
        "Following up on my previous message. Any thoughts?",
        "Just checking in - did you get a chance to review my proposal?",
        "I sent over some information last week. Would you like to discuss?"
    ]
    
    for _, conv in conversations_df.iterrows():
        num_messages = conv['totalMessages']
        intent = conv['intent']
        
        for msg_idx in range(num_messages):
            is_from_them = msg_idx % 2 == 1
            
            message_time = datetime.strptime(conv['lastMessageAt'], '%Y-%m-%d %H:%M:%S') - timedelta(
                hours=(num_messages - msg_idx) * random.randint(2, 48)
            )
            
            if is_from_them:
                message_text = random.choice(message_templates.get(intent, message_templates['unclear']))
            else:
                message_text = random.choice(our_templates).replace('{name}', conv['personName'].split()[0]).replace('{company}', fake.company())
            
            message = {
                'messageId': str(uuid.uuid4())[:8],
                'chatId': conv['chatId'],
                'timestamp': message_time.strftime('%Y-%m-%d %H:%M:%S'),
                'direction': 'inbound' if is_from_them else 'outbound',
                'senderName': conv['personName'] if is_from_them else 'You',
                'messageText': message_text,
                'channel': 'LinkedIn'
            }
            messages.append(message)
    
    return pd.DataFrame(messages)

def generate_all_dummy_data():
    campaigns = generate_campaigns(3)
    conversations = generate_conversations(campaigns, 50)
    messages = generate_messages(conversations)
    
    for idx, campaign in campaigns.iterrows():
        campaign_convos = conversations[conversations['campaignId'] == campaign['campaignId']]
        campaigns.at[idx, 'totalReplies'] = len(campaign_convos)
        hot_leads = len(campaign_convos[campaign_convos['intent'] == 'hot_lead'])
        campaigns.at[idx, 'conversionRate'] = round((hot_leads / campaign['totalSent'] * 100), 1) if campaign['totalSent'] > 0 else 0
    
    return campaigns, conversations, messages

if __name__ == '__main__':
    campaigns, conversations, messages = generate_all_dummy_data()
    print(f"Generated {len(campaigns)} campaigns")
    print(f"Generated {len(conversations)} conversations")
    print(f"Generated {len(messages)} messages")
