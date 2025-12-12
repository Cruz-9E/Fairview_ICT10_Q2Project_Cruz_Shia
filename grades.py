from pyscript import display, document
from js import alert

# Function is triggered when the "Calculate GWA" button is clicked
def general_weighted_average(e):
    output_section = document.getElementById('gwa_output_section')
    
    # Clear previous output and hide the section first
    document.getElementById('student_info').innerHTML = ''
    document.getElementById('summary').innerHTML = ''
    document.getElementById('output').innerHTML = ''
    output_section.style.display = 'none' 

    # Get Student Name Inputs
    first_name = str(document.getElementById('first_name').value)
    last_name = str(document.getElementById('last_name').value)

    try:
        # Get grades from the input fields and convert them to floating-point numbers
        sci = float(document.getElementById('sci').value)
        math = float(document.getElementById('math').value)
        eng = float(document.getElementById('eng').value)
        fil = float(document.getElementById('fil').value)
        ict = float(document.getElementById('ict').value)
        pe = float(document.getElementById('pe').value)
    except ValueError:
        # Display an alert if any input field is empty
        alert("Please enter a valid grade (number) for all subjects.")
        # If validation fails, exit the function and keep the output hidden
        return
    
    # Calculate the sum of (Grade * Unit) for all subjects
    weighted_sum = (sci * 5 + math * 5 + eng * 5 + fil * 3 + ict * 3 + pe * 2)
    
    # Calculate the total number of units used in the calculation
    total_units = (5 * 3) + (3 * 2) + 2 
    
    # Calculate the General Weighted Average (GWA = Weighted Sum / Total Units)
    gwa = weighted_sum / total_units
    
    # Lists for subject names and grades used for the summary
    subjects = ['Science', 'Math', 'English', 'Filipino', 'ICT', 'PE']
    grades = [sci, math, eng, fil, ict, pe]
    
    # Build the summary string for display in the output box
    summary = ""
    for subject, grade in zip(subjects, grades):
        summary += f"{subject}: {grade:.0f}\n"

    # Display results
    display(f"Name: {first_name} {last_name}", target="student_info")
    display(summary, target='summary')
    display(f'Your general weighted average is {gwa:.2f}', target='output')
    
    # Make the output section visible ONLY if the calculation was successful
    output_section.style.display = 'block'