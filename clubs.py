from pyscript import document

# Dictionary containing all club information
CLUB_DATA = {
    # Intentionally missing data to test fallback
    'robotics': {
        'name': 'Robotics Club',
        'details': None
    },
    'marching_band': {
        'name': 'Marching Band',
        'details': """Description: Practice musical instruments and perform in school events.
Advisor: Mr. Emilio Alumno
Meeting Time: Tuesday and Wednesday 03:00-4:30 PM
Venue: Band Room
Members: 45"""
    },
    'glee_club': {
        'name': 'Glee Club',
        'details': """Description: Practice your vocal skills and perform in school events.
Advisor: Mr. Denver Martin
Meeting Time: Monday 03:00- 05:00 PM
Venue: High School Music Room
Members: 28"""
    },
    'dance_club': {
        'name': 'Dance Club',
        'details': """Description: Practice your dancing skills and perform in school events.
Advisor: Mr. Alfred Cases
Meeting Time: Tuesday 03:00 - 05:00 PM
Venue: Teatro Preciosa
Members: 26"""
    },
    'math_club': {
        'name': 'Math Club',
        'details': """Description: Engage in problem-solving and preparation for math competitions.
Advisor: Mr. Nicole Gabuya
Meeting Time: Monday 02:30- 03:00 PM
Venue: Room 404
Members: 15"""
    },
    'science_club': {
        'name': 'Science Club',
        'details': """Description: Deal with hands-on experiments and exploration of various scientific fields.
Advisor: Ms. Jameelyn Maramag
Meeting Time: Tuesday 03:00 - 04:00 PM
Venue: Room 404
Members: 22"""
    },
    'comm_arts_club': {
        'name': 'Communications Arts Club',
        'details': """Description: Develop skills in speaking and writing.
Advisor: Ms. Yannis Fernandez
Meeting Time: Wednesday 03:00 - 04:00 PM, Friday 03:00 - 04:00 PM
Venue: Room 406
Members: 12"""
    },
    'cocc': {
        'name': 'COCC (Cadet Officer Candidate Course)',
        'details': """Description: Leadership training and discipline through military-style drills.
Advisor: SSgt. Jemima David PA (Res)
Meeting Time: Wednesday 02:30 -04:30 PM
Venue: Quadrangle/ Teatro Preciosa
Members: 30"""
    },
    'soc_sci_club': {
        'name': 'Social Science Club',
        'details': """Description: Discuss and research on historical, political, and social issues.
Advisor: Mr. Roberto Lim
Meeting Time: Tuesday 03:00 - 4:00 PM
Venue: Room 409
Members: 16"""
    },
    'volleyball': {
        'name': 'Volleyball Varsity',
        'details': """Description: Train your volleyball skills.
Advisor: Mr. Adrian Ruiz
Meeting Time: Wednesday 03:00 - 04:00 PM
Venue: Quadrangle
Members: 15"""
    },
    'basketball': {
        'name': 'Basketball Varsity',
        'details': """Description: Train your basketball skills.
Advisor: Mr. Adrian Ruiz
Meeting Time: Monday 03:00 - 04:00 PM
Venue: Quadrangle
Members: 15"""
    }
} # For the number of members, I am just putting random numbers for demonstration.

# Function is triggered when the "Show Club Information" button is clicked
def display_club_info(e):
    select_element = document.getElementById('club-select')
    club_value = select_element.value
    
    # Lookup the information using the selected value
    info = CLUB_DATA.get(club_value)
    
    # Get the HTML elements where we display the output
    name_target = document.getElementById('club_name_display')
    details_target = document.getElementById('club_details')
    
    # Check if the club data exists AND if the 'details' field is not None
    if info and info['details']:
        name_target.innerText = info['name']
        details_target.innerText = info['details']
    else:
        # Data is incomplete or missing (this will catch the 'robotics' section)
        club_name = info['name'] if info else "Club Information"
        name_target.innerText = club_name
        details_target.innerText = "Data not available for this club. Please check back later for full details."