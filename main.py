from pyscript import document

# ===== CLUB DATA DICTIONARY =====
# Dictionary containing all information for each school club
# Each club has: name, description, meeting time, location, moderator, and number of members
club_data = {
    "chess_club": {
        "name": "Chess Club",
        "description": "A club for chess enthusiasts of all skill levels.",
        "meeting_time": "Every Wednesday 3:30-5:00 PM",
        "location": "Room 405",
        "moderator": "Mr. Santos",
        "members": 20
    },
    "marching_band": {
        "name": "Marching Band",
        "description": "A musical ensemble that combines instrumental music with coordinated movement.",
        "meeting_time": "Tuesday and Wednesday 03:00-4:30 PM",
        "location": "Band Room",
        "moderator": "Mr. Emilio Alumno",
        "members": 45
    },
    "glee_club": {
        "name": "Glee Club",
        "description": "A vocal ensemble focused on choral singing and musical performances.",
        "meeting_time": "Monday 03:00-05:00 PM",
        "location": "High School Music Room",
        "moderator": "Mr. Denver Martin",
        "members": 30
    },
    "dance_club": {
        "name": "Dance Club",
        "description": "A club dedicated to various dance styles and choreography.",
        "meeting_time": "Tuesday 03:00-05:00 PM",
        "location": "Teatro Preciosa",
        "moderator": "Mr. Alfred Cases",
        "members": 25
    },
    "math_club": {
        "name": "Math Club",
        "description": "A club for students passionate about mathematics and problem-solving.",
        "meeting_time": "Monday 02:30-03:00 PM",
        "location": "Room 404",
        "moderator": "Mr. Nicole Gabuya",
        "members": 20
    },
    "science_club": {
        "name": "Science Club",
        "description": "A club focused on scientific exploration and experiments.",
        "meeting_time": "Tuesday 03:00-04:00 PM",
        "location": "Room 404",
        "moderator": "Ms. Jameelyn Maramag",
        "members": 35
    },
    "communications_arts": {
        "name": "Communications Arts Club",
        "description": "A club dedicated to developing communication skills and writing.",
        "meeting_time": "Wednesday 03:00-04:00 PM, Friday 03:00-04:00 PM",
        "location": "Room 406",
        "moderator": "Ms. Yannis Fernandez",
        "members": 28
    },
    "cocc": {
        "name": "COCC (Cadet Officer Candidate Course)",
        "description": "A military training program that develops leadership and discipline.",
        "meeting_time": "Wednesday 02:30-04:30 PM",
        "location": "Quadrangle/Teatro Preciosa",
        "moderator": "SSgt. Jemima David PA (Res)",
        "members": 40
    },
    "social_science": {
        "name": "Social Science Club",
        "description": "A club focused on understanding society, culture, and human behavior.",
        "meeting_time": "Tuesday 03:00-4:00 PM",
        "location": "Room 409",
        "moderator": "Mr. Roberto Lim",
        "members": 22
    },
    "volleyball_varsity": {
        "name": "Volleyball Varsity",
        "description": "The school's competitive volleyball team for tournaments.",
        "meeting_time": "Wednesday 03:00-04:00 PM",
        "location": "Quadrangle",
        "moderator": "Mr. Adrian Ruiz",
        "members": 15
    },
    "basketball_varsity": {
        "name": "Basketball Varsity",
        "description": "The school's competitive basketball team for tournaments.",
        "meeting_time": "Monday 03:00-04:00 PM",
        "location": "Quadrangle",
        "moderator": "Mr. Adrian Ruiz",
        "members": 12
    }
}


# FUNCTION 1: GET SELECTED CLUB 
# Purpose: Retrieves the club selection from the dropdown menu

def get_selected_club():
    selected = document.getElementById('clubSelect').value
    return selected


# FUNCTION 2: GET CLUB INFORMATION 
# Purpose: Retrieves club information from the dictionary

def get_club_info(club_key):
    return club_data[club_key]


#  FUNCTION 3: FORMAT CLUB DISPLAY 
# Purpose: Creates formatted text to display club information


def format_club_display(club):
   
    display_text = f"""{club['name']}
Description: {club['description']}
Meeting Time: {club['meeting_time']}
Location: {club['location']}
Advisor: {club['moderator']}
Number of Members: {club['members']}
Category: Academic"""
    
    return display_text


#  FUNCTION 4: SHOW DISPLAY BOX 
# Purpose: Makes the club information display box visible

def show_display_box(content):
    # Set the text content
    document.getElementById('clubDisplay').textContent = content
    # Make the display box visible
    document.getElementById('clubDisplay').style.display = 'block'


#  FUNCTION 5: HIDE DISPLAY BOX 
# Purpose: Hides the club information display box
def hide_display_box():
    document.getElementById('clubDisplay').style.display = 'none'


#  MAIN FUNCTION: DISPLAY CLUB INFORMATION 
# Purpose: Main function that handles the entire process of displaying club info
# This is called when the "Show Club Information" button is clicked

def display_club_information(event):
    # Step 1: Get the selected club from dropdown
    selected_club = get_selected_club()
    
    # Step 2: Validate - check if user actually selected a club
    if selected_club == "":
        # If no club selected, hide the display box
        hide_display_box()
        return
    
    # Step 3: Get club information from dictionary
    club_info = get_club_info(selected_club)
    
    # Step 4: Format the club information into text
    formatted_display = format_club_display(club_info)
    
    # Step 5: Display the formatted information
    show_display_box(formatted_display)