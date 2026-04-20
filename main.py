from pyscript import display, document

classmates = []

def add_classmate(event):
    name = document.querySelector("#name").value
    section = document.querySelector("#section").value
    subject = document.querySelector("#subject").value
    
    if name and section:
        classmates.append({"name": name, "section": section, "subject": subject})
        
        # Clear inputs
        document.querySelector("#name").value = ""
        document.querySelector("#section").value = ""
        document.querySelector("#subject").value = ""
        
        # Display feedback
        display("Added successfully!", target="output", append=False)
    else:
        display("Please fill in Name and Section", target="output", append=False)

def show_classmates(event):
    output_div = document.querySelector("#output")
    
    output_div.innerHTML = "" 
    
    if not classmates:
        display("No classmates added yet.", target="output")
        return

    result = "<ul>"
    for c in classmates:
        result += f"<li><b>{c['name']}</b> ({c['section']}) - Likes {c['subject']}</li>"
