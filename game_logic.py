import random

MALE_NAMES = ['James', 'Oliver', 'William', 'Noah', 'Liam', 'Benjamin', 'Lucas', 'Mason',
              'Ethan', 'Alexander', 'Michael', 'Daniel', 'Henry', 'Jackson', 'Sebastian',
              'Aiden', 'Matthew', 'Samuel', 'David', 'Joseph', 'Carter', 'Owen', 'Wyatt',
              'Jack', 'Luke', 'Gabriel', 'Anthony', 'Isaac', 'Dylan', 'Ryan', 'Nathan', 'Caleb']

FEMALE_NAMES = ['Emma', 'Olivia', 'Ava', 'Isabella', 'Sophia', 'Mia', 'Charlotte', 'Amelia',
                'Harper', 'Evelyn', 'Abigail', 'Emily', 'Elizabeth', 'Sofia', 'Madison',
                'Scarlett', 'Victoria', 'Aria', 'Grace', 'Chloe', 'Camila', 'Penelope',
                'Riley', 'Zoey', 'Nora', 'Lily', 'Eleanor', 'Hannah', 'Addison', 'Layla']

LAST_NAMES = ['Smith', 'Johnson', 'Williams', 'Jones', 'Brown', 'Davis', 'Miller', 'Wilson',
              'Moore', 'Taylor', 'Anderson', 'Thomas', 'Jackson', 'White', 'Harris', 'Martin',
              'Thompson', 'Garcia', 'Martinez', 'Robinson', 'Clark', 'Rodriguez', 'Lewis',
              'Lee', 'Walker', 'Hall', 'Allen', 'Young', 'Hernandez', 'King', 'Wright', 'Scott']

COUNTRIES = {
    'United States': '🇺🇸', 'United Kingdom': '🇬🇧', 'Canada': '🇨🇦',
    'Australia': '🇦🇺', 'France': '🇫🇷', 'Germany': '🇩🇪', 'Japan': '🇯🇵',
    'Brazil': '🇧🇷', 'Spain': '🇪🇸', 'Italy': '🇮🇹', 'Mexico': '🇲🇽',
    'India': '🇮🇳', 'South Korea': '🇰🇷', 'Sweden': '🇸🇪', 'Netherlands': '🇳🇱',
}

COMPANY_PREFIXES = ['Global', 'National', 'Metro', 'Prime', 'Elite', 'Apex', 'Summit', 'Crown', 'Peak', 'Stellar']
COMPANY_SUFFIXES = ['Corp', 'Inc', 'Group', 'Solutions', 'Partners', 'Associates', 'Enterprises', 'Industries']

JOBS = [
    # (title, min_salary, max_salary, smarts_req, looks_req, field, level)
    ('Cashier', 22000, 32000, 0, 0, 'Retail', 1),
    ('Waiter', 20000, 48000, 0, 0, 'Hospitality', 1),
    ('Janitor', 20000, 35000, 0, 0, 'Services', 1),
    ('Delivery Driver', 28000, 45000, 20, 0, 'Logistics', 1),
    ('Customer Service Rep', 28000, 45000, 35, 0, 'Business', 1),
    ('Retail Manager', 35000, 58000, 40, 0, 'Retail', 2),
    ('Sales Associate', 30000, 65000, 35, 40, 'Business', 1),
    ('Office Admin', 32000, 55000, 50, 0, 'Business', 1),
    ('Accountant', 50000, 95000, 65, 0, 'Finance', 2),
    ('Financial Analyst', 62000, 130000, 68, 0, 'Finance', 3),
    ('Marketing Manager', 55000, 115000, 60, 45, 'Business', 3),
    ('Software Engineer', 75000, 185000, 70, 0, 'Technology', 3),
    ('Data Scientist', 80000, 175000, 75, 0, 'Technology', 3),
    ('Senior Engineer', 120000, 250000, 78, 0, 'Technology', 4),
    ('Lawyer', 70000, 260000, 75, 0, 'Law', 3),
    ('Doctor', 150000, 360000, 85, 0, 'Medicine', 4),
    ('Surgeon', 250000, 500000, 90, 0, 'Medicine', 5),
    ('Teacher', 35000, 68000, 60, 0, 'Education', 2),
    ('Professor', 65000, 130000, 78, 0, 'Education', 4),
    ('Nurse', 45000, 95000, 60, 0, 'Healthcare', 2),
    ('Chef', 30000, 125000, 45, 0, 'Culinary', 2),
    ('Artist', 12000, 150000, 0, 0, 'Arts', 1),
    ('Musician', 10000, 600000, 0, 0, 'Entertainment', 1),
    ('Actor', 15000, 1000000, 0, 60, 'Entertainment', 1),
    ('Journalist', 35000, 110000, 65, 0, 'Media', 2),
    ('Architect', 60000, 155000, 70, 0, 'Design', 3),
    ('Pharmacist', 90000, 155000, 75, 0, 'Healthcare', 3),
    ('Psychologist', 65000, 135000, 70, 0, 'Healthcare', 3),
    ('Police Officer', 45000, 88000, 45, 0, 'Law Enforcement', 2),
    ('Pilot', 80000, 210000, 70, 0, 'Aviation', 3),
    ('Engineer', 65000, 155000, 70, 0, 'Engineering', 3),
    ('Real Estate Agent', 30000, 200000, 50, 50, 'Real Estate', 2),
    ('CEO', 200000, 2000000, 85, 60, 'Business', 5),
    ('Entrepreneur', -30000, 2000000, 60, 0, 'Business', 3),
    ('Athlete', 25000, 5000000, 0, 0, 'Sports', 2),
    ('Model', 20000, 800000, 0, 85, 'Fashion', 2),
    ('Veterinarian', 80000, 150000, 72, 0, 'Healthcare', 3),
    ('Dentist', 120000, 220000, 78, 0, 'Healthcare', 4),
    ('Social Worker', 35000, 65000, 55, 0, 'Social Services', 2),
    ('Plumber', 45000, 95000, 30, 0, 'Trades', 2),
    ('Electrician', 50000, 100000, 35, 0, 'Trades', 2),
]

UNIVERSITIES = [
    {'name': 'Harvard University', 'prestige': 100, 'tuition': 57000, 'smarts_req': 90},
    {'name': 'MIT', 'prestige': 99, 'tuition': 59000, 'smarts_req': 92},
    {'name': 'Stanford University', 'prestige': 98, 'tuition': 56000, 'smarts_req': 90},
    {'name': 'Yale University', 'prestige': 95, 'tuition': 61000, 'smarts_req': 87},
    {'name': 'Princeton University', 'prestige': 96, 'tuition': 57000, 'smarts_req': 88},
    {'name': 'Columbia University', 'prestige': 90, 'tuition': 65000, 'smarts_req': 85},
    {'name': 'Duke University', 'prestige': 87, 'tuition': 58000, 'smarts_req': 82},
    {'name': 'NYU', 'prestige': 82, 'tuition': 56000, 'smarts_req': 76},
    {'name': 'University of California', 'prestige': 80, 'tuition': 40000, 'smarts_req': 72},
    {'name': 'University of Michigan', 'prestige': 77, 'tuition': 32000, 'smarts_req': 68},
    {'name': 'State University', 'prestige': 55, 'tuition': 15000, 'smarts_req': 45},
    {'name': 'Community College', 'prestige': 30, 'tuition': 5000, 'smarts_req': 0},
]

MAJORS = [
    {'name': 'Computer Science', 'emoji': '💻', 'smarts_boost': 8, 'salary_mult': 1.4},
    {'name': 'Business Administration', 'emoji': '📊', 'smarts_boost': 5, 'salary_mult': 1.2},
    {'name': 'Medicine', 'emoji': '🏥', 'smarts_boost': 10, 'salary_mult': 2.0},
    {'name': 'Law', 'emoji': '⚖️', 'smarts_boost': 8, 'salary_mult': 1.6},
    {'name': 'Engineering', 'emoji': '⚙️', 'smarts_boost': 8, 'salary_mult': 1.35},
    {'name': 'Psychology', 'emoji': '🧠', 'smarts_boost': 4, 'salary_mult': 1.0},
    {'name': 'Arts & Humanities', 'emoji': '🎨', 'smarts_boost': 3, 'salary_mult': 0.85},
    {'name': 'Education', 'emoji': '📚', 'smarts_boost': 4, 'salary_mult': 0.9},
    {'name': 'Finance', 'emoji': '💰', 'smarts_boost': 6, 'salary_mult': 1.3},
    {'name': 'Biology', 'emoji': '🔬', 'smarts_boost': 7, 'salary_mult': 1.1},
    {'name': 'Political Science', 'emoji': '🏛️', 'smarts_boost': 5, 'salary_mult': 1.0},
    {'name': 'Marketing', 'emoji': '📣', 'smarts_boost': 5, 'salary_mult': 1.1},
]

EVENTS = {
    'baby': [
        {'id': 'first_steps', 'text': 'You took your first steps! Your parents cheered.', 'effects': {'happiness': 5}, 'emoji': '👣', 'type': 'milestone'},
        {'id': 'first_word', 'text': 'You said your first word! Your parents burst into tears of joy.', 'effects': {'happiness': 8, 'smarts': 3}, 'emoji': '🗣️', 'type': 'milestone'},
        {'id': 'colic', 'text': 'You had terrible colic for weeks. Nobody slept.', 'effects': {'health': -5, 'happiness': -5}, 'emoji': '😢', 'type': 'bad'},
        {'id': 'baby_laugh', 'text': 'You laughed for the very first time. Your parents melted.', 'effects': {'happiness': 10}, 'emoji': '😂', 'type': 'good'},
        {'id': 'ear_infection', 'text': 'You got an ear infection. The doctor prescribed antibiotics.', 'effects': {'health': -8}, 'emoji': '😷', 'type': 'bad'},
        {'id': 'early_talker', 'text': 'You were talking in full sentences before most babies!', 'effects': {'smarts': 6, 'happiness': 3}, 'emoji': '🌟', 'type': 'good'},
        {'id': 'daycare', 'text': 'You started daycare. After a rough first week, you love it.', 'effects': {'happiness': 5, 'smarts': 2}, 'emoji': '🏫', 'type': 'neutral'},
        {'id': 'baby_genius', 'text': 'Your parents read to you every night. You seem to love it!', 'effects': {'smarts': 4, 'happiness': 3}, 'emoji': '📖', 'type': 'good'},
        {'id': 'crawling', 'text': 'You started crawling and immediately got into everything.', 'effects': {'health': 3, 'happiness': 5}, 'emoji': '🐣', 'type': 'good'},
        {'id': 'teeth', 'text': 'You\'re teething. Everyone knows it.', 'effects': {'health': -3, 'happiness': -5}, 'emoji': '😤', 'type': 'bad'},
    ],
    'child': [
        {'id': 'straight_a', 'text': 'You got straight A\'s on your report card!', 'effects': {'smarts': 8, 'happiness': 10}, 'emoji': '📚', 'type': 'good'},
        {'id': 'failed_test', 'text': 'You failed a math test. Your parents were disappointed.', 'effects': {'smarts': -3, 'happiness': -6}, 'emoji': '📝', 'type': 'bad'},
        {'id': 'new_friend', 'text': 'You made a best friend at school! You two are inseparable.', 'effects': {'happiness': 12}, 'emoji': '👫', 'type': 'good'},
        {'id': 'playground_fall', 'text': 'You fell off the monkey bars and scraped your knee badly.', 'effects': {'health': -6, 'happiness': -4}, 'emoji': '🤕', 'type': 'bad'},
        {'id': 'spelling_bee', 'text': 'You won the school spelling bee! The whole school cheered.', 'effects': {'smarts': 6, 'happiness': 12}, 'emoji': '🏆', 'type': 'good'},
        {'id': 'birthday_party', 'text': 'Your birthday party was amazing. All your friends came!', 'effects': {'happiness': 15}, 'emoji': '🎂', 'type': 'good'},
        {'id': 'teacher_compliment', 'text': 'Your teacher told your parents you\'re gifted and a joy in class.', 'effects': {'happiness': 8, 'smarts': 4}, 'emoji': '🌟', 'type': 'good'},
        {'id': 'learned_bike', 'text': 'You finally learned to ride a bike! Only took three scraped knees.', 'effects': {'health': 5, 'happiness': 12}, 'emoji': '🚲', 'type': 'good'},
        {'id': 'got_pet', 'text': 'Your parents surprised you with a puppy for your birthday!', 'effects': {'happiness': 20}, 'emoji': '🐕', 'type': 'good'},
        {'id': 'sick_week', 'text': 'The flu wiped you out for a whole week.', 'effects': {'health': -10, 'happiness': -5}, 'emoji': '🤒', 'type': 'bad'},
        {'id': 'summer_camp', 'text': 'Summer camp was incredible. New friends, archery, campfires!', 'effects': {'happiness': 14, 'health': 5}, 'emoji': '⛺', 'type': 'good'},
        {'id': 'family_vacation', 'text': 'Family road trip to the beach! Best summer ever.', 'effects': {'happiness': 15}, 'emoji': '🏖️', 'type': 'good'},
        {'id': 'broken_arm', 'text': 'You broke your arm attempting a backflip off the swings.', 'effects': {'health': -15, 'happiness': -10}, 'emoji': '🦴', 'type': 'bad'},
        {'id': 'joined_team', 'text': 'You made the school soccer team! Practice three times a week.', 'effects': {'health': 10, 'happiness': 12}, 'emoji': '⚽', 'type': 'good'},
        {'id': 'art_class', 'text': 'Your art teacher displayed your painting in the school hallway!', 'effects': {'happiness': 10, 'smarts': 2}, 'emoji': '🎨', 'type': 'good'},
        {'id': 'science_fair', 'text': 'You won second place at the science fair!', 'effects': {'smarts': 8, 'happiness': 10}, 'emoji': '🔬', 'type': 'good'},
        {'id': 'class_clown', 'text': 'You made the whole class laugh but got sent to the principal.', 'effects': {'happiness': 5, 'smarts': -3}, 'emoji': '😄', 'type': 'neutral'},
        {'id': 'library', 'text': 'You discovered the school library and became a regular visitor.', 'effects': {'smarts': 6, 'happiness': 4}, 'emoji': '📖', 'type': 'good'},
        {'id': 'fight', 'text': 'You got into a fight at school. Both of you got detention.', 'effects': {'health': -5, 'happiness': -8}, 'emoji': '👊', 'type': 'bad'},
        {'id': 'best_teacher', 'text': 'Your favorite teacher inspired you to love learning.', 'effects': {'smarts': 5, 'happiness': 8}, 'emoji': '👩‍🏫', 'type': 'good'},
        {
            'id': 'bully_choice',
            'text': 'A bully keeps picking on a smaller kid at school. What do you do?',
            'emoji': '😤',
            'type': 'choice',
            'choices': [
                {'text': '🦸 Stand up for them!', 'effects': {'happiness': 12}, 'outcome': 'You stood up to the bully! The kid became your friend and you felt incredible.'},
                {'text': '🚶 Walk away', 'effects': {'happiness': -5}, 'outcome': 'You walked away. The guilt lingered for a while.'},
                {'text': '😈 Join in', 'effects': {'happiness': -15}, 'outcome': 'You joined in. It felt awful immediately and you regretted it for years.'},
            ]
        },
        {
            'id': 'candy_money',
            'text': 'You found £20 on the pavement on the way to school!',
            'emoji': '💵',
            'type': 'choice',
            'choices': [
                {'text': '👮 Turn it in', 'effects': {'happiness': 8, 'money': 20}, 'outcome': 'You turned it in at the office. Nobody claimed it, so they let you keep it! +£20'},
                {'text': '🍬 Spend it on sweets', 'effects': {'happiness': 10, 'health': -5, 'money': 0}, 'outcome': 'You bought an obscene amount of sweets. Tummy ache was worth it.'},
                {'text': '💰 Pocket it', 'effects': {'happiness': 5, 'money': 20}, 'outcome': 'Finders keepers. £20 richer and only a tiny bit guilty.'},
            ]
        },
        {
            'id': 'skip_school',
            'text': 'Your friend dares you to skip school and go to the arcade.',
            'emoji': '🎮',
            'type': 'choice',
            'choices': [
                {'text': '🎮 Skip school!', 'effects': {'happiness': 12, 'smarts': -6}, 'outcome': 'The arcade was epic but you missed a quiz. Parents found out.'},
                {'text': '📚 Go to school', 'effects': {'smarts': 5, 'happiness': -3}, 'outcome': 'You went to class like a good student. Your friend called you a nerd.'},
            ]
        },
        {
            'id': 'dare',
            'text': 'Your friends dare you to jump your bike over a ramp they built.',
            'emoji': '🚵',
            'type': 'choice',
            'choices': [
                {'text': '🚀 Do it!', 'effects': {'happiness': 15, 'health': -10}, 'outcome': 'You did it! But you crashed on landing. Coolest scar ever, though.'},
                {'text': '😅 Chicken out', 'effects': {'happiness': -8}, 'outcome': 'You chickened out. They teased you for a week. No regrets though.'},
            ]
        },
    ],
    'teen': [
        {'id': 'pimples', 'text': 'Puberty arrived and so did a face full of acne.', 'effects': {'looks': -8, 'happiness': -6}, 'emoji': '😬', 'type': 'bad'},
        {'id': 'glow_up', 'text': 'You had a serious glow-up this year. Everyone noticed.', 'effects': {'looks': 12, 'happiness': 10}, 'emoji': '✨', 'type': 'good'},
        {'id': 'sports_star', 'text': 'You became the star player on the school team! Scouts are watching.', 'effects': {'health': 10, 'happiness': 14, 'looks': 5}, 'emoji': '🏆', 'type': 'good'},
        {'id': 'prom', 'text': 'Prom night! An unforgettable evening with music, dancing, and drama.', 'effects': {'happiness': 16}, 'emoji': '🎭', 'type': 'good'},
        {'id': 'social_drama', 'text': 'Your friend group exploded in drama. Everyone took sides.', 'effects': {'happiness': -12}, 'emoji': '😱', 'type': 'bad'},
        {'id': 'first_job', 'text': 'You landed your first part-time job at a coffee shop!', 'effects': {'happiness': 10, 'smarts': 3}, 'emoji': '☕', 'type': 'good'},
        {
            'id': 'drivers_license',
            'text': 'You\'re 17 — time to take your driving theory test!',
            'emoji': '🚗', 'type': 'driving_test', 'min_age': 17,
            'choices': [
                {'text': 'Pass', 'effects': {'happiness': 20}, 'outcome': 'You passed your driving theory test! You can now book your practical. Freedom is coming!'},
                {'text': 'Fail', 'effects': {'happiness': -8}, 'outcome': 'You failed the theory test. You can retake it next year. Embarrassing.'},
            ]
        },
        {'id': 'fender_bender', 'text': 'You reversed into a parked car. Your parents were furious.', 'effects': {'happiness': -12, 'health': -3}, 'emoji': '💥', 'type': 'bad'},
        {'id': 'scholarship', 'text': 'A scholarship offer arrived in the mail! Your hard work paid off!', 'effects': {'happiness': 16, 'smarts': 5}, 'emoji': '🎓', 'type': 'good'},
        {'id': 'detention', 'text': 'You talked back to a teacher and spent a week in detention.', 'effects': {'happiness': -6}, 'emoji': '😠', 'type': 'bad'},
        {'id': 'student_council', 'text': 'You ran for student council and won! Now you\'re class president.', 'effects': {'happiness': 14, 'smarts': 4}, 'emoji': '🗳️', 'type': 'good'},
        {'id': 'class_trip', 'text': 'Your class went to a national park. Hiking, wildlife, campfires!', 'effects': {'happiness': 12, 'health': 6}, 'emoji': '🏔️', 'type': 'good'},
        {'id': 'music_band', 'text': 'You started a band with friends in the garage. You\'re actually good.', 'effects': {'happiness': 12, 'smarts': 3}, 'emoji': '🎸', 'type': 'good'},
        {'id': 'grounded', 'text': 'You broke curfew and got grounded for a month. Worth it? Debatable.', 'effects': {'happiness': -10}, 'emoji': '😒', 'type': 'bad'},
        {'id': 'viral_moment', 'text': 'A video of you doing something silly went viral. Mixed feelings.', 'effects': {'happiness': 5, 'looks': -3}, 'emoji': '📱', 'type': 'neutral'},
        {'id': 'honor_roll', 'text': 'You made the honor roll! Your parents took you out to dinner.', 'effects': {'smarts': 8, 'happiness': 10}, 'emoji': '🌟', 'type': 'good'},
        {'id': 'heartbreak_teen', 'text': 'Your first relationship ended. You were devastated.', 'effects': {'happiness': -15}, 'emoji': '💔', 'type': 'bad'},
        {'id': 'volunteering', 'text': 'You started volunteering at an animal shelter on weekends.', 'effects': {'happiness': 10, 'smarts': 2}, 'emoji': '🐾', 'type': 'good'},
        {
            'id': 'first_crush',
            'text': 'You have a massive crush on someone in your class. What do you do?',
            'emoji': '💕',
            'type': 'choice',
            'choices': [
                {'text': '💌 Ask them out!', 'effects': {'happiness': 18}, 'outcome': 'They said YES! Your first date was awkward and perfect. You\'re official!'},
                {'text': '😶 Suffer in silence', 'effects': {'happiness': -8}, 'outcome': 'You said nothing and watched them date someone else. Regret is a teacher.'},
                {'text': '📝 Send an anonymous note', 'effects': {'happiness': 8}, 'outcome': 'They found the note and were flattered. The mystery remains unsolved.'},
            ]
        },
        {
            'id': 'party_invitation',
            'text': 'You\'re invited to a party where you know alcohol will be there.',
            'emoji': '🎉',
            'type': 'choice',
            'choices': [
                {'text': '🚫 Skip it', 'effects': {'happiness': -5, 'health': 5}, 'outcome': 'You stayed home. Responsible, but FOMO hit hard.'},
                {'text': '🧃 Go and stay sober', 'effects': {'happiness': 12, 'health': 0}, 'outcome': 'You went, had fun, and stayed sober. Respect earned.'},
                {'text': '🍺 Party hard', 'effects': {'happiness': 5, 'health': -12}, 'outcome': 'You overdid it. Woke up feeling terrible. Your parents almost found out.'},
            ]
        },
        {
            'id': 'study_choice',
            'text': 'Finals week. The biggest test of the year is tomorrow.',
            'emoji': '📖',
            'type': 'choice',
            'choices': [
                {'text': '📚 Pull an all-nighter', 'effects': {'smarts': 12, 'health': -8, 'happiness': -5}, 'outcome': 'You pulled an all-nighter and aced it! You\'re exhausted but victorious.'},
                {'text': '😴 Study then sleep', 'effects': {'smarts': 5, 'health': 5}, 'outcome': 'You studied smart and got enough sleep. Solid performance, no regrets.'},
                {'text': '📱 Procrastinate', 'effects': {'smarts': -10, 'happiness': 5}, 'outcome': 'You scrolled your phone all night. The test was an absolute disaster.'},
            ]
        },
        {
            'id': 'shoplifting',
            'text': 'Your friends dare you to pocket a candy bar from the corner store.',
            'emoji': '🍫',
            'type': 'choice',
            'choices': [
                {'text': '✅ Take the dare', 'effects': {'happiness': -8, 'health': -3}, 'outcome': 'You got caught. Store called your parents. Most embarrassing moment ever.'},
                {'text': '❌ Refuse', 'effects': {'happiness': 6}, 'outcome': 'You refused. They called you a coward, but you kept your record clean.'},
            ]
        },
        {
            'id': 'cheat_test',
            'text': 'You didn\'t study and there\'s a huge test today. Your classmate offers to let you copy.',
            'emoji': '📋',
            'type': 'choice',
            'choices': [
                {'text': '📋 Copy the answers', 'effects': {'smarts': -5, 'happiness': -5}, 'outcome': 'You got caught. Zero on the test and a call home. Terrible idea.'},
                {'text': '✏️ Do your best', 'effects': {'smarts': 3, 'happiness': 3}, 'outcome': 'You winged it and did better than expected. Integrity intact.'},
            ]
        },
    ],
    'young_adult': [
        {'id': 'graduated_hs', 'text': 'You graduated high school! Tossed your cap with everyone else.', 'effects': {'happiness': 16}, 'emoji': '🎓', 'type': 'milestone'},
        {'id': 'college_friends', 'text': 'You made some of the best friends of your life at university.', 'effects': {'happiness': 16}, 'emoji': '🤝', 'type': 'good'},
        {'id': 'college_fail', 'text': 'Your GPA tanked this semester. Way too much partying.', 'effects': {'smarts': -8, 'happiness': -8}, 'emoji': '📉', 'type': 'bad'},
        {'id': 'internship', 'text': 'You landed a prestigious internship at a top company!', 'effects': {'smarts': 6, 'happiness': 12}, 'emoji': '💼', 'type': 'good'},
        {'id': 'first_apartment', 'text': 'Your first apartment. Tiny, overpriced, and completely yours.', 'effects': {'happiness': 14}, 'emoji': '🏠', 'type': 'good'},
        {'id': 'road_trip', 'text': 'Epic cross-country road trip with your best friends. Memories for life.', 'effects': {'happiness': 20, 'health': 5}, 'emoji': '🚗', 'type': 'good'},
        {'id': 'heartbreak', 'text': 'Your serious relationship ended suddenly. Heartbreak is real.', 'effects': {'happiness': -20}, 'emoji': '💔', 'type': 'bad'},
        {'id': 'first_real_salary', 'text': 'Your first real paycheck landed. You stared at it for a long time.', 'effects': {'happiness': 16}, 'emoji': '💰', 'type': 'good'},
        {'id': 'student_debt', 'text': 'The student loan repayment letters started arriving. Yikes.', 'effects': {'happiness': -12}, 'emoji': '📬', 'type': 'bad'},
        {'id': 'gym_transformation', 'text': 'You got really into fitness. The results are undeniable.', 'effects': {'health': 14, 'looks': 10, 'happiness': 8}, 'emoji': '💪', 'type': 'good'},
        {'id': 'music_festival', 'text': 'A weekend music festival with friends. Absolutely unforgettable.', 'effects': {'happiness': 16, 'health': -5}, 'emoji': '🎵', 'type': 'good'},
        {'id': 'travel_abroad', 'text': 'You spent a semester abroad in Europe. Life-changing perspective.', 'effects': {'happiness': 18, 'smarts': 6}, 'emoji': '✈️', 'type': 'good'},
        {'id': 'job_rejection', 'text': 'Your dream company rejected you. The email was brutal.', 'effects': {'happiness': -12}, 'emoji': '📭', 'type': 'bad'},
        {'id': 'promoted_early', 'text': 'You got promoted after only one year! Your boss loves you.', 'effects': {'happiness': 14, 'smarts': 4}, 'emoji': '📈', 'type': 'good'},
        {'id': 'quarter_life_crisis', 'text': 'You\'re questioning everything about your direction in life.', 'effects': {'happiness': -10}, 'emoji': '🤔', 'type': 'bad'},
        {
            'id': 'college_choice',
            'text': 'Time to decide: university or dive straight into work?',
            'emoji': '🎓',
            'type': 'choice',
            'choices': [
                {'text': '🎓 Go to university', 'effects': {'smarts': 15}, 'outcome': 'You enrolled! Expensive and chaotic, but doors will open.', 'action': 'start_college'},
                {'text': '💼 Start working', 'effects': {'happiness': 5}, 'outcome': 'You jumped in! Earning money from day one while friends rack up debt.', 'action': 'start_working'},
            ]
        },
        {
            'id': 'startup_offer',
            'text': 'A hot startup wants to hire you. 30% more pay but risky and demanding.',
            'emoji': '🚀',
            'type': 'choice',
            'choices': [
                {'text': '🚀 Take the leap!', 'effects': {'happiness': 10, 'health': -5}, 'outcome': 'You joined the startup! Intense hours, but the potential is huge.', 'money_mult': 1.3},
                {'text': '🏢 Stay safe', 'effects': {'happiness': -3}, 'outcome': 'Stability wins. You wonder what could have been.'},
            ]
        },
        {
            'id': 'roommate_conflict',
            'text': 'Your roommate is a nightmare. They\'re messy, loud, and rude.',
            'emoji': '🏠',
            'type': 'choice',
            'choices': [
                {'text': '🗣️ Confront them', 'effects': {'happiness': 8}, 'outcome': 'You had a real talk. Things improved dramatically. Respect earned.'},
                {'text': '😤 Suffer in silence', 'effects': {'happiness': -10, 'health': -5}, 'outcome': 'You said nothing. Six months of misery followed.'},
                {'text': '🏃 Move out', 'effects': {'happiness': 12}, 'outcome': 'You found a new place. More expensive but absolutely worth it.'},
            ]
        },
    ],
    'adult': [
        {'id': 'promotion', 'text': 'You got a significant promotion! New title, new salary, new stress.', 'effects': {'happiness': 16}, 'emoji': '📈', 'type': 'good'},
        {'id': 'home_purchase', 'text': 'You bought your first home! Terrifying mortgage, but it\'s YOURS.', 'effects': {'happiness': 22}, 'emoji': '🏡', 'type': 'milestone'},
        {'id': 'bonus', 'text': 'You received a massive year-end bonus! The biggest of your career.', 'effects': {'happiness': 14}, 'emoji': '💰', 'type': 'good'},
        {'id': 'layoff', 'text': 'Company downsizing. You were called in for "a quick chat."', 'effects': {'happiness': -22, 'health': -10}, 'emoji': '📦', 'type': 'bad'},
        {'id': 'health_scare', 'text': 'A routine checkup flagged something concerning. Stressful weeks followed.', 'effects': {'health': -12, 'happiness': -16}, 'emoji': '🏥', 'type': 'bad'},
        {'id': 'dream_vacation', 'text': 'You finally took that dream vacation. Worth every penny.', 'effects': {'happiness': 22, 'health': 6}, 'emoji': '✈️', 'type': 'good'},
        {'id': 'midlife_crisis', 'text': 'You bought a motorcycle and started questioning everything.', 'effects': {'happiness': -14, 'health': -3}, 'emoji': '🏍️', 'type': 'bad'},
        {'id': 'investment_win', 'text': 'Your long-term investments are performing brilliantly!', 'effects': {'happiness': 14}, 'emoji': '📈', 'type': 'good'},
        {'id': 'investment_loss', 'text': 'The market crashed hard. Your portfolio took a serious hit.', 'effects': {'happiness': -14}, 'emoji': '📉', 'type': 'bad'},
        {'id': 'divorce', 'text': 'Your marriage ended in divorce. Painful, but maybe necessary.', 'effects': {'happiness': -28}, 'emoji': '💔', 'type': 'bad'},
        {'id': 'new_hobby', 'text': 'You discovered a passion for painting and you\'re actually talented.', 'effects': {'happiness': 12, 'smarts': 3}, 'emoji': '🎨', 'type': 'good'},
        {'id': 'back_pain', 'text': 'Your back has been killing you. The doctor says it\'s from sitting.', 'effects': {'health': -8, 'happiness': -6}, 'emoji': '🪑', 'type': 'bad'},
        {'id': 'marathon', 'text': 'You trained for and ran your first marathon! You didn\'t die!', 'effects': {'health': 16, 'happiness': 20, 'looks': 5}, 'emoji': '🏃', 'type': 'good'},
        {'id': 'charity_work', 'text': 'You started organizing charity events at work. Deeply fulfilling.', 'effects': {'happiness': 12}, 'emoji': '❤️', 'type': 'good'},
        {'id': 'kitchen_accident', 'text': 'You badly burned yourself cooking. Emergency room visit required.', 'effects': {'health': -10, 'happiness': -8}, 'emoji': '🔥', 'type': 'bad'},
        {'id': 'promotion_passed', 'text': 'You were passed over for a promotion you deserved. Infuriating.', 'effects': {'happiness': -14}, 'emoji': '😤', 'type': 'bad'},
        {'id': 'work_friend', 'text': 'You became close friends with a colleague. Lunches became essential.', 'effects': {'happiness': 10}, 'emoji': '🤝', 'type': 'good'},
        {'id': 'anniversary', 'text': 'Your 10-year wedding anniversary. You renewed your vows!', 'effects': {'happiness': 18}, 'emoji': '💑', 'type': 'good'},
        {
            'id': 'marriage_proposal',
            'text': 'You\'ve been with your partner for years. Is it time to propose?',
            'emoji': '💍',
            'type': 'choice',
            'choices': [
                {'text': '💍 Get down on one knee!', 'effects': {'happiness': 28}, 'outcome': 'They said YES! Best moment of your life.', 'action': 'get_married'},
                {'text': '⏳ Wait a bit longer', 'effects': {'happiness': -5}, 'outcome': 'You decided to wait. Your partner seemed a little deflated.'},
            ]
        },
        {
            'id': 'child_decision',
            'text': 'You and your partner have been talking about having children.',
            'emoji': '👶',
            'type': 'choice',
            'choices': [
                {'text': '👶 Start a family!', 'effects': {'happiness': 22}, 'outcome': 'A beautiful baby arrived! Life transformed completely — and beautifully.', 'action': 'have_child'},
                {'text': '💼 Focus on careers', 'effects': {'happiness': 4}, 'outcome': 'You both agreed to keep building your careers. Smart, but the question lingers.'},
                {'text': '🤔 Not ready yet', 'effects': {'happiness': 0}, 'outcome': 'You\'re still figuring it out. No rush.'},
            ]
        },
        {
            'id': 'job_offer_abroad',
            'text': 'A company in another country is offering you a life-changing opportunity.',
            'emoji': '🌍',
            'type': 'choice',
            'choices': [
                {'text': '✈️ Grab it!', 'effects': {'happiness': 12, 'smarts': 6}, 'outcome': 'You packed everything and moved! Scary, exhilarating, and unforgettable.'},
                {'text': '🏠 Stay home', 'effects': {'happiness': -6}, 'outcome': 'Home is home. The offer nags at you for years though.'},
            ]
        },
        {
            'id': 'business_idea',
            'text': 'You have a business idea that could be huge. Risk everything or stay safe?',
            'emoji': '💡',
            'type': 'choice',
            'choices': [
                {'text': '🚀 Start the business!', 'effects': {'happiness': 10, 'health': -8}, 'outcome': 'You quit your job and started the company. Chaos and excitement await.', 'action': 'start_business'},
                {'text': '🤔 Do it on the side', 'effects': {'happiness': 8, 'health': -5}, 'outcome': 'You kept your job and worked nights on the project. Exhausting but smart.'},
                {'text': '🏢 Stick with the job', 'effects': {'happiness': -5}, 'outcome': 'You played it safe. No regrets? Maybe a few.'},
            ]
        },
    ],
    'senior': [
        {'id': 'retirement', 'text': 'You retired! Decades of work, and now it\'s your time.', 'effects': {'happiness': 22}, 'emoji': '🌅', 'type': 'milestone'},
        {'id': 'grandchild', 'text': 'You became a grandparent! Nothing in life prepared you for this love.', 'effects': {'happiness': 28}, 'emoji': '👴', 'type': 'milestone'},
        {'id': 'world_travel', 'text': 'You and your partner are traveling the world in retirement!', 'effects': {'happiness': 22, 'health': 6}, 'emoji': '✈️', 'type': 'good'},
        {'id': 'health_decline', 'text': 'Your body is reminding you that time keeps moving.', 'effects': {'health': -16, 'happiness': -6}, 'emoji': '❤️‍🩹', 'type': 'bad'},
        {'id': 'wisdom', 'text': 'Young people come to you for advice. Your perspective is invaluable.', 'effects': {'happiness': 12, 'smarts': 5}, 'emoji': '🦉', 'type': 'good'},
        {'id': 'memoir', 'text': 'You started writing your memoirs. What a life you\'ve lived.', 'effects': {'happiness': 14}, 'emoji': '✍️', 'type': 'good'},
        {'id': 'old_friends', 'text': 'You reconnected with childhood friends at your high school reunion.', 'effects': {'happiness': 16}, 'emoji': '🤝', 'type': 'good'},
        {'id': 'spouse_health', 'text': 'Your spouse\'s health has become a serious concern.', 'effects': {'happiness': -12, 'health': -5}, 'emoji': '💊', 'type': 'bad'},
        {'id': 'volunteer', 'text': 'You volunteer three days a week at the local food bank.', 'effects': {'happiness': 16}, 'emoji': '❤️', 'type': 'good'},
        {'id': 'garden', 'text': 'Your garden is the envy of the entire neighborhood.', 'effects': {'happiness': 12, 'health': 6}, 'emoji': '🌻', 'type': 'good'},
        {'id': 'fall', 'text': 'You took a nasty fall. The recovery took months.', 'effects': {'health': -18, 'happiness': -10}, 'emoji': '🩺', 'type': 'bad'},
        {'id': 'family_gathering', 'text': 'A massive family reunion. Three generations under one roof.', 'effects': {'happiness': 20}, 'emoji': '👨‍👩‍👧‍👦', 'type': 'good'},
        {'id': 'dementia_scare', 'text': 'You\'ve been more forgetful lately. The doctor says it\'s normal aging — for now.', 'effects': {'health': -10, 'happiness': -12}, 'emoji': '🧠', 'type': 'bad'},
        {'id': 'lifetime_achievement', 'text': 'You received a lifetime achievement award from your industry.', 'effects': {'happiness': 20}, 'emoji': '🏅', 'type': 'good'},
        {'id': 'pet_comfort', 'text': 'Your cat curls up with you every evening. Pure comfort.', 'effects': {'happiness': 10, 'health': 3}, 'emoji': '🐱', 'type': 'good'},
        {
            'id': 'retirement_where',
            'text': 'You\'ve retired! Where will you spend your golden years?',
            'emoji': '🌴',
            'type': 'choice',
            'choices': [
                {'text': '🏖️ Move somewhere warm', 'effects': {'happiness': 18, 'health': 8}, 'outcome': 'You moved to the coast! Every morning feels like a vacation.'},
                {'text': '🏠 Stay home', 'effects': {'happiness': 10}, 'outcome': 'Home is where the memories are. You wouldn\'t trade it for anything.'},
                {'text': '✈️ Travel the world', 'effects': {'happiness': 22, 'health': -5}, 'outcome': 'You packed light and started your world adventure. Extraordinary.'},
            ]
        },
    ]
}


def get_age_bracket(age):
    if age <= 3:
        return 'baby'
    elif age <= 11:
        return 'child'
    elif age <= 17:
        return 'teen'
    elif age <= 25:
        return 'young_adult'
    elif age <= 60:
        return 'adult'
    else:
        return 'senior'


class Character:
    def __init__(self, name=None, gender=None, country=None):
        self.gender = gender or random.choice(['male', 'female'])
        name_pool = MALE_NAMES if self.gender == 'male' else FEMALE_NAMES
        self.name = name or random.choice(name_pool)
        self.last_name = random.choice(LAST_NAMES)
        self.country = country or random.choice(list(COUNTRIES.keys()))
        self.age = 0

        self.health = random.randint(55, 90)
        self.happiness = random.randint(55, 90)
        self.smarts = random.randint(25, 75)
        self.looks = random.randint(25, 75)

        self.money = 0.0
        self.debt = 0.0

        self.alive = True
        self.cause_of_death = None

        self.education = {
            'level': 'none',
            'school': None,
            'university': None,
            'major': None,
            'gpa': 0.0,
            'years_in_school': 0,
            'graduated': False
        }

        self.career = {
            'job': None,
            'company': None,
            'field': None,
            'years': 0,
            'salary': 0,
            'performance': 50,
            'level': 1
        }

        self.relationships = {
            'parents': self._gen_parents(),
            'siblings': self._gen_siblings(),
            'friends': [],
            'romantic_partner': None,
            'spouse': None,
            'children': []
        }

        self.traits = self._gen_traits()
        self.life_log = []
        self.achievements = []

        self.life_log.append({
            'age': 0,
            'text': f'You were born in {self.country}! Welcome to the world, {self.name}!',
            'emoji': '👶',
            'type': 'milestone'
        })

    def _gen_parents(self):
        return {
            'mother': {
                'name': random.choice(FEMALE_NAMES) + ' ' + self.last_name,
                'alive': True, 'health': random.randint(55, 90),
                'relationship': random.randint(50, 100),
                'age': random.randint(22, 38)
            },
            'father': {
                'name': random.choice(MALE_NAMES) + ' ' + self.last_name,
                'alive': True, 'health': random.randint(55, 90),
                'relationship': random.randint(50, 100),
                'age': random.randint(24, 40)
            }
        }

    def _gen_siblings(self):
        count = random.choices([0, 1, 2, 3], weights=[25, 35, 28, 12])[0]
        siblings = []
        for _ in range(count):
            g = random.choice(['male', 'female'])
            pool = MALE_NAMES if g == 'male' else FEMALE_NAMES
            siblings.append({
                'name': random.choice(pool),
                'gender': g,
                'age_offset': random.randint(-8, 8),
                'relationship': random.randint(30, 90),
                'alive': True
            })
        return siblings

    def _gen_traits(self):
        all_traits = ['ambitious', 'creative', 'athletic', 'social butterfly', 'introvert',
                      'generous', 'stubborn', 'lucky', 'charming', 'bookworm',
                      'adventurous', 'cautious', 'optimistic', 'cynical', 'empathetic']
        return random.sample(all_traits, random.randint(1, 3))

    def clamp(self):
        self.health = max(0, min(100, self.health))
        self.happiness = max(0, min(100, self.happiness))
        self.smarts = max(0, min(100, self.smarts))
        self.looks = max(0, min(100, self.looks))

    def apply(self, effects):
        self.health += effects.get('health', 0)
        self.happiness += effects.get('happiness', 0)
        self.smarts += effects.get('smarts', 0)
        self.looks += effects.get('looks', 0)
        self.money += effects.get('money', 0)
        self.clamp()

    def avatar(self):
        if self.age <= 3:
            return '👶'
        elif self.age <= 11:
            return '🧒' if self.gender == 'male' else '👧'
        elif self.age <= 17:
            return '🧑' if self.gender == 'male' else '👩'
        elif self.age <= 60:
            return '👨' if self.gender == 'male' else '👩'
        else:
            return '👴' if self.gender == 'male' else '👵'

    def life_stage(self):
        stages = {(0, 3): 'Infant', (4, 11): 'Child', (12, 17): 'Teenager',
                  (18, 25): 'Young Adult', (26, 60): 'Adult', (61, 150): 'Senior'}
        for (lo, hi), stage in stages.items():
            if lo <= self.age <= hi:
                return stage
        return 'Senior'

    def full_name(self):
        return f'{self.name} {self.last_name}'

    def country_flag(self):
        return COUNTRIES.get(self.country, '🌍')

    def to_dict(self):
        return {k: v for k, v in self.__dict__.items()}

    @classmethod
    def from_dict(cls, d):
        obj = cls.__new__(cls)
        obj.__dict__.update(d)
        return obj


class GameEngine:
    def __init__(self, char):
        self.char = char

    def age_up(self):
        char = self.char
        if not char.alive:
            return {'error': 'dead'}

        char.age += 1
        bracket = get_age_bracket(char.age)

        self._tick_family()
        self._natural_aging()
        self._career_tick()
        self._education_tick()

        year_events = []
        pending_choices = []

        age = char.age
        available = [e for e in EVENTS.get(bracket, [])
                     if not self._recently_seen(e['id'])
                     and age >= e.get('min_age', 0)
                     and age <= e.get('max_age', 150)]
        if not available:
            available = [e for e in EVENTS.get(bracket, [])
                         if age >= e.get('min_age', 0)
                         and age <= e.get('max_age', 150)]

        picks = random.sample(available, min(random.randint(2, 4), len(available)))

        for ev in picks:
            if ev.get('type') in ('choice', 'driving_test'):
                pending_choices.append(ev)
            else:
                char.apply(ev.get('effects', {}))
                entry = {'age': char.age, 'text': ev['text'],
                         'emoji': ev.get('emoji', '📌'), 'type': ev.get('type', 'neutral'),
                         'id': ev['id']}
                char.life_log.append(entry)
                year_events.append(entry)

        death = self._check_death()
        if death:
            char.alive = False
            char.cause_of_death = death
            entry = {'age': char.age,
                     'text': f'You passed away at age {char.age} from {death}.',
                     'emoji': '💀', 'type': 'death'}
            char.life_log.append(entry)
            year_events.append(entry)

        char.clamp()

        return {
            'events': year_events,
            'pending_choices': pending_choices,
            'character': char.to_dict(),
            'alive': char.alive,
        }

    def _recently_seen(self, event_id):
        recent = [e.get('id') for e in self.char.life_log[-30:]]
        return event_id in recent

    def _tick_family(self):
        char = self.char
        for key in ['mother', 'father']:
            p = char.relationships['parents'][key]
            if not p['alive']:
                continue
            p['age'] += 1
            death_base = max(0, (p['age'] - 65) * 0.008)
            if p['health'] < 30:
                death_base += 0.04
            if random.random() < death_base and p['age'] > 60:
                p['alive'] = False
                char.happiness -= 22
                char.clamp()
                entry = {
                    'age': char.age,
                    'text': f'Your {"mother" if key == "mother" else "father"}, {p["name"]}, passed away at age {p["age"]}. 💔',
                    'emoji': '💔', 'type': 'bad'
                }
                char.life_log.append(entry)

        for sib in char.relationships['siblings']:
            sib['age_offset'] = sib.get('age_offset', 0)

        if char.relationships['spouse']:
            sp = char.relationships['spouse']
            sp['age'] = sp.get('age', char.age) + 1
            if sp['alive']:
                death_chance = max(0, (sp['age'] - 70) * 0.01)
                if random.random() < death_chance and sp['age'] > 70:
                    sp['alive'] = False
                    char.happiness -= 30
                    char.clamp()
                    entry = {
                        'age': char.age,
                        'text': f'Your beloved spouse {sp["name"]} passed away. You are heartbroken.',
                        'emoji': '💔', 'type': 'bad'
                    }
                    char.life_log.append(entry)

        for child in char.relationships['children']:
            child['age'] = child.get('age', 0) + 1

    def _natural_aging(self):
        char = self.char
        age = char.age

        if 13 <= age <= 20:
            char.looks += random.randint(-1, 3)
        elif 21 <= age <= 35:
            char.looks += random.randint(-1, 1)
        elif 36 <= age <= 50:
            char.looks -= random.randint(0, 2)
        elif age > 50:
            char.looks -= random.randint(1, 3)
            char.health -= random.randint(0, 2)

        if age > 65:
            char.health -= random.randint(1, 3)

        if char.education['level'] in ('high_school', 'college') and not char.education['graduated']:
            char.smarts += random.randint(0, 2)

        if 'athletic' in char.traits:
            char.health += 1
        if 'bookworm' in char.traits:
            char.smarts += 1
        if 'optimistic' in char.traits:
            char.happiness += 1

        char.clamp()

    def _career_tick(self):
        char = self.char
        if not char.career['job'] or char.age < 16:
            return

        char.career['years'] += 1
        salary = char.career['salary']

        char.money += salary
        char.money -= char.debt * 0.1 if char.debt > 0 else 0

        perf = char.career['performance']
        if random.random() < 0.15 and perf > 60:
            raise_pct = random.uniform(0.03, 0.12)
            char.career['salary'] = int(salary * (1 + raise_pct))
            entry = {
                'age': char.age,
                'text': f'You got a {raise_pct*100:.0f}% raise at work! New salary: ${char.career["salary"]:,}',
                'emoji': '💵', 'type': 'good', 'id': f'raise_{char.age}'
            }
            char.life_log.append(entry)

        if random.random() < 0.05 and perf < 40:
            char.career['job'] = None
            char.career['salary'] = 0
            entry = {
                'age': char.age,
                'text': f'You were fired from your job. Time to find something new.',
                'emoji': '📦', 'type': 'bad', 'id': f'fired_{char.age}'
            }
            char.life_log.append(entry)
            char.happiness -= 15
            char.clamp()

        char.career['performance'] = max(20, min(100,
            perf + random.randint(-5, 8) + (3 if char.smarts > 70 else 0)
        ))

    def _education_tick(self):
        char = self.char
        edu = char.education

        if edu['level'] == 'none' and char.age == 5:
            edu['level'] = 'primary'
            entry = {
                'age': char.age,
                'text': f'You started primary school! A whole new world opened up.',
                'emoji': '🏫', 'type': 'milestone', 'id': 'start_school'
            }
            char.life_log.append(entry)

        elif edu['level'] == 'primary' and char.age == 12:
            edu['level'] = 'high_school'
            entry = {
                'age': char.age,
                'text': f'You started high school! Things just got a whole lot more complicated.',
                'emoji': '🏫', 'type': 'milestone', 'id': 'start_hs'
            }
            char.life_log.append(entry)

        elif edu['level'] == 'high_school' and char.age == 18:
            edu['level'] = 'graduated_hs'
            edu['graduated'] = True
            entry = {
                'age': char.age,
                'text': f'You graduated high school! The world is your oyster.',
                'emoji': '🎓', 'type': 'milestone', 'id': 'grad_hs'
            }
            char.life_log.append(entry)

        elif edu['level'] == 'college':
            edu['years_in_school'] = edu.get('years_in_school', 0) + 1
            if edu['years_in_school'] >= 4:
                edu['level'] = 'graduated_college'
                edu['graduated'] = True
                char.smarts += 10
                char.clamp()
                entry = {
                    'age': char.age,
                    'text': f'You graduated from {edu["university"]} with a degree in {edu["major"]}! 🎓',
                    'emoji': '🎓', 'type': 'milestone', 'id': 'grad_college'
                }
                char.life_log.append(entry)

    def _check_death(self):
        char = self.char
        if char.health <= 0:
            return random.choice(['heart failure', 'organ failure', 'severe illness', 'injury complications'])

        age = char.age
        chance = 0.0
        if age >= 70:
            chance = (age - 69) * 0.006
        if age >= 80:
            chance = (age - 79) * 0.025
        if age >= 90:
            chance = 0.20

        if char.health < 25:
            chance += 0.025

        if random.random() < chance:
            if age < 65:
                return random.choice(['heart attack', 'cancer', 'stroke', 'accident'])
            else:
                return random.choice(['natural causes', 'heart failure', 'stroke', 'pneumonia', 'old age'])
        return None

    def resolve_choice(self, event_id, choice_idx):
        char = self.char
        all_events = []
        for evs in EVENTS.values():
            all_events.extend(evs)

        event = next((e for e in all_events if e.get('id') == event_id), None)
        if not event:
            return {'error': 'Event not found'}

        choices = event.get('choices', [])
        if choice_idx >= len(choices):
            return {'error': 'Invalid choice'}

        chosen = choices[choice_idx]
        char.apply(chosen.get('effects', {}))

        entry = {
            'age': char.age,
            'text': chosen['outcome'],
            'emoji': event.get('emoji', '💭'),
            'type': 'choice_result',
            'id': f'choice_{event_id}_{char.age}'
        }
        char.life_log.append(entry)

        action_data = {}
        action = chosen.get('action')
        if action:
            action_data = self._handle_action(action)

        char.clamp()
        return {
            'outcome': chosen['outcome'],
            'effects': chosen.get('effects', {}),
            'log_entry': entry,
            'action_data': action_data,
            'character': char.to_dict()
        }

    def _handle_action(self, action):
        char = self.char
        if action == 'start_college':
            eligible = [u for u in UNIVERSITIES if char.smarts >= u['smarts_req']]
            if not eligible:
                eligible = [UNIVERSITIES[-1]]
            best = max(eligible, key=lambda u: u['prestige'])
            char.education['level'] = 'college'
            char.education['university'] = best['name']
            char.education['years_in_school'] = 0
            char.debt += best['tuition'] * 4
            if not char.education.get('major'):
                char.education['major'] = random.choice(MAJORS)['name']
            return {'university': best['name']}

        elif action == 'start_working':
            return self.find_job()

        elif action == 'get_married':
            g = 'female' if char.gender == 'male' else 'male'
            pool = FEMALE_NAMES if g == 'female' else MALE_NAMES
            spouse = {
                'name': random.choice(pool) + ' ' + random.choice(LAST_NAMES),
                'gender': g,
                'age': char.age + random.randint(-6, 6),
                'relationship': 85,
                'alive': True
            }
            char.relationships['spouse'] = spouse
            char.relationships['romantic_partner'] = spouse
            return {'spouse': spouse['name']}

        elif action == 'have_child':
            g = random.choice(['male', 'female'])
            pool = MALE_NAMES if g == 'male' else FEMALE_NAMES
            child = {'name': random.choice(pool), 'gender': g, 'age': 0, 'relationship': 95}
            char.relationships['children'].append(child)
            return {'child': child['name']}

        elif action == 'start_business':
            char.career['job'] = 'Entrepreneur'
            char.career['company'] = f'{char.name}\'s Ventures'
            char.career['field'] = 'Business'
            char.career['salary'] = random.randint(30000, 80000)
            return {'company': char.career['company']}

        return {}

    def do_activity(self, activity):
        char = self.char
        activities = {
            'exercise': {'effects': {'health': 9, 'looks': 4, 'happiness': 4}, 'text': '🏋️ You hit the gym hard. You\'re looking and feeling stronger!', 'cost': 0},
            'study': {'effects': {'smarts': 11, 'happiness': -2}, 'text': '📚 You spent the afternoon studying. Knowledge is the best investment.', 'cost': 0},
            'meditate': {'effects': {'happiness': 10, 'health': 4}, 'text': '🧘 You meditated for an hour. Calm washed over everything.', 'cost': 0},
            'party': {'effects': {'happiness': 14, 'health': -7}, 'text': '🎉 You went out and partied all night. Worth every bit of the hangover.', 'cost': 80},
            'doctor': {'effects': {'health': 18}, 'text': '🏥 The doctor gave you a thorough checkup. You feel reassured.', 'cost': 250},
            'therapist': {'effects': {'happiness': 14}, 'text': '🛋️ Your therapy session was deeply insightful. You feel understood.', 'cost': 180},
            'vacation': {'effects': {'happiness': 22, 'health': 8}, 'text': '✈️ You took a proper vacation! You came back a new person.', 'cost': 2500},
            'spa': {'effects': {'happiness': 12, 'looks': 6, 'health': 5}, 'text': '💆 A full spa day. Your skin is glowing and your mind is clear.', 'cost': 200},
            'hobby': {'effects': {'happiness': 10, 'smarts': 4}, 'text': '🎨 You spent time on your passion project. Pure joy.', 'cost': 0},
            'read': {'effects': {'smarts': 7, 'happiness': 4}, 'text': '📖 You finished an excellent book. Your mind is buzzing.', 'cost': 15},
            'cook': {'effects': {'happiness': 8, 'health': 5}, 'text': '👨‍🍳 You cooked an amazing meal from scratch. Delicious and nutritious.', 'cost': 30},
            'volunteer': {'effects': {'happiness': 14}, 'text': '❤️ You spent the day volunteering. Nothing fills the heart like helping others.', 'cost': 0},
        }

        if activity not in activities:
            return {'error': 'Unknown activity'}

        act = activities[activity]
        cost = act.get('cost', 0)

        if cost > char.money:
            return {'error': f'Not enough money! This costs ${cost:,.0f}.'}

        char.money -= cost
        char.apply(act['effects'])

        entry = {
            'age': char.age,
            'text': act['text'],
            'emoji': act['text'][0],
            'type': 'activity',
            'id': f'activity_{activity}_{char.age}'
        }
        char.life_log.append(entry)

        return {'success': True, 'text': act['text'], 'effects': act['effects'], 'character': char.to_dict()}

    def relationship_action(self, target_key, person_name, action):
        char = self.char
        actions = {
            'spend_time': {'effects': {'happiness': 7}, 'rel_boost': 12, 'text': f'You spent quality time with {person_name}. Your bond grew stronger.', 'cost': 0},
            'call': {'effects': {'happiness': 4}, 'rel_boost': 6, 'text': f'You had a lovely phone call with {person_name}. It was really nice to catch up.', 'cost': 0},
            'gift': {'effects': {'happiness': 10}, 'rel_boost': 18, 'text': f'You gave {person_name} a thoughtful gift. They were genuinely touched.', 'cost': 60},
            'argue': {'effects': {'happiness': -7}, 'rel_boost': -18, 'text': f'You had a big argument with {person_name}. Words were said that can\'t be unsaid.', 'cost': 0},
        }

        if action not in actions:
            return {'error': 'Unknown action'}

        act = actions[action]
        if act['cost'] > char.money:
            return {'error': 'Not enough money.'}

        char.money -= act['cost']
        char.apply(act['effects'])

        entry = {
            'age': char.age,
            'text': act['text'],
            'emoji': '🤝' if action != 'argue' else '😠',
            'type': 'relationship',
            'id': f'rel_{action}_{char.age}'
        }
        char.life_log.append(entry)

        return {'success': True, 'text': act['text'], 'character': char.to_dict()}

    def find_job(self):
        char = self.char
        if char.age < 16:
            return {'error': 'You\'re too young to work full time.'}

        eligible = [j for j in JOBS
                    if char.smarts >= j[2] and char.looks >= j[3]]
        if not eligible:
            eligible = [JOBS[0]]

        if char.education.get('level') in ('graduated_college', 'college'):
            eligible = [j for j in eligible if j[6] >= 2] or eligible

        chosen = random.choice(eligible[-10:] if len(eligible) > 10 else eligible)
        title, min_s, max_s, _, _, field, level = chosen

        salary = random.randint(min_s, max_s)
        company = f'{random.choice(COMPANY_PREFIXES)} {field} {random.choice(COMPANY_SUFFIXES)}'

        char.career = {
            'job': title, 'company': company, 'field': field,
            'years': 0, 'salary': salary, 'performance': random.randint(50, 75), 'level': level
        }

        entry = {
            'age': char.age,
            'text': f'💼 You got a job as a {title} at {company}! Starting salary: ${salary:,}/yr',
            'emoji': '💼', 'type': 'career', 'id': f'new_job_{char.age}'
        }
        char.life_log.append(entry)

        return {'success': True, 'job': title, 'salary': salary, 'character': char.to_dict()}

    def choose_major(self, major_name):
        char = self.char
        major = next((m for m in MAJORS if m['name'] == major_name), None)
        if not major:
            return {'error': 'Invalid major'}
        if char.education['level'] != 'college':
            return {'error': 'You\'re not in college'}

        char.education['major'] = major_name
        char.smarts += major['smarts_boost']
        char.clamp()

        entry = {
            'age': char.age,
            'text': f'📚 You declared {major["emoji"]} {major_name} as your major!',
            'emoji': major['emoji'], 'type': 'milestone', 'id': f'major_{char.age}'
        }
        char.life_log.append(entry)
        return {'success': True, 'character': char.to_dict()}
