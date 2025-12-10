from js import document
from pyodide.ffi import create_proxy

club_info = {
    "comm-arts": {
        "name": "Communication Arts Club<br><small>Creative Expression & Media</small>",
        "description": "Develop speaking, writing, and media skills.<br>Activities include:<br>• Journalism<br>• Speech Practice<br>• Short Film Projects",
        "meeting_time": "Fridays at 3:30-5:00 PM <br>",
        "location": "Room 202 (2nd Floor) <br>",
        "advisor": "Ms. Inigo (Club Moderator) <br>",
        "members": "24 Active Members <br>",
        "tag": "Arts & Media <br> Creative"
    },
    "math": {
        "name": "Math Guild<br><small>Problem Solvers Society</small>",
        "description": "Problem-solving, competitions, and math enrichment.<br>Activities include:<br>• Math Competitions<br>• Tutorial Sessions<br>• Math Games",
        "meeting_time": "Wednesdays at 3:30-5:00 PM <br>",
        "location": "Room 221 (2nd Floor) <br>",
        "advisor": "Mr. Mondejar (Math Department) <br>",
        "members": "18 Active Members <br>",
        "tag": "STEM <br> Mathematics"
    },
    "science": {
        "name": "Science Club<br><small>Discovery & Innovation</small>",
        "description": "Hands-on experiments and research.<br>Activities include:<br>• Lab Experiments<br>• Science Fair<br>• Research Projects",
        "meeting_time": "Tuesdays at 3:45-5:15 PM <br>",
        "location": "Science Lab (2nd Floor) <br>",
        "advisor": "Ms. Cielo (Science Department) <br>",
        "members": "20 Active Members <br>",
        "tag": "STEM <br> Sciences"
    },
    "social": {
        "name": "Social Sciences Club<br><small>History & Society</small>",
        "description": "Explore history and social studies.<br>Activities include:<br>• Debates<br>• Research<br>• Community Projects",
        "meeting_time": "Thursdays at 3:30-4:45 PM <br>",
        "location": "Room 208 (2nd Floor) <br>",
        "advisor": "Mr. Pena (Social Studies Department) <br>",
        "members": "16 Active Members <br>",
        "tag": "Humanities <br> Social Sciences"
    },
    "glee": {
        "name": "Glee Club<br><small>Voices in Harmony</small>",
        "description": "Vocal music and performances.<br>Activities include:<br>• Choir Practice<br>• Voice Training<br>• Performances",
        "meeting_time": "Mondays at 4:00-5:30 PM <br>",
        "location": "Music Room (2nd Floor) <br>",
        "advisor": "Ms. Llanes (Music Department) <br>",
        "members": "26 Active Members <br>",
        "tag": "Performing Arts <br> Music"
    },
    "dance": {
        "name": "Dance Club<br><small>Rhythm & Motion</small>",
        "description": "Dance training and performances.<br>Activities include:<br>• Choreography<br>• Dance Practice<br>• Stage Shows",
        "meeting_time": "Thursdays at 3:00-5:00 PM <br>",
        "location": "Room 220 (2nd Floor) <br>",
        "advisor": "Ms. Llanes (Dance Department) <br>",
        "members": "22 Active Members <br>",
        "tag": "Performing Arts <br> Dance"
    },
    "cocc": {
        "name": "Cadet Officer Candidate Course<br><small>Leadership Training/Citizenship Advancement Training</small>",
        "description": "Military leadership training.<br>Activities include:<br>• Drills<br>• Physical Training<br>• Leadership Skills",
        "meeting_time": "Fridays at 3:00-5:00 PM <br>",
        "location": "Training Grounds<br>School Field <br>",
        "advisor": "Sir Canlas (Leadership Training/Citizenship Advancement Training Department) <br>",
        "members": "30 Active Members <br>",
        "tag": "Leadership <br> Military Training"
    }
}

def show_club_info(e=None):
    selected = document.getElementById("club-select").value
    
    title_el = document.getElementById("club-title")
    desc_el = document.getElementById("club-desc")
    tag_el = document.getElementById("club-tag")
    extra_el = document.getElementById("club-extra")
    
    imgs = document.querySelectorAll("#club-info .media img")
    for img in imgs:
        try:
            img.style.display = "none"
        except Exception:
            pass

    if not selected or selected not in club_info:
        title_el.innerHTML = "No club selected"
        desc_el.innerHTML = "Click 'Show Club Information' to view details."
        tag_el.innerHTML = "School Club"
        extra_el.innerHTML = ""
        return

    info = club_info[selected]
    title_el.innerHTML = info["name"]
    desc_el.innerHTML = info["description"]
    tag_el.innerHTML = info["tag"]
    extra_el.innerHTML = f"Meeting: {info['meeting_time']}  •  Location: {info['location']}  •  Advisor: {info['advisor']}  •  Members: {info['members']}"

    for img in imgs:
        try:
            if img.getAttribute("data-club") == selected:
                img.style.display = "block"
                break
        except Exception:
            pass

# Attach button click event
btn = document.getElementById("show-info")
btn.addEventListener("click", create_proxy(show_club_info))