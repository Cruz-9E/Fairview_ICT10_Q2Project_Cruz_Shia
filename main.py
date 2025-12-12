from pyscript import document

# Function is triggered when the "Read More" button is clicked
def toggle_content(e):
    # Get the hidden content container element
    content = document.getElementById('more-content')
    # Get the 'Read More' button element
    button = document.getElementById('read-more-btn')

    # Check the current display state of the content
    if content.style.display == "none":
        # Content is hidden, so show it
        content.style.display = "block"
        button.innerText = "Read Less"
    else:
        # Content is visible, so hide it
        content.style.display = "none"
        button.innerText = "Read More"