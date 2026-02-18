from pyscript import display, document


def Intramurals_2526(e):
    document.getElementById('output').innerHTML = ' '

    Sagot1 = document.querySelector('input[name="Yes_or_no1"]:checked').value
    Sagot2 = document.querySelector('input[name="Yes_or_no2"]:checked').value

    # This will output when you do your registrations or have a med cert or not.
    if Sagot1 == "yes" and Sagot2 == "yes":
        display(f'You are now officially part of the Intramurals! Welcome!', target='output')
    elif Sagot1 == "yes" and Sagot2 == "no":
        display(f'You must get the medical certficate first.', target='output')
    elif Sagot1 == "no" and Sagot2 == "yes":
        display(f'You must answer the online registration first.', target='output')
    elif Sagot1 == "no" and Sagot2 == "no":
        display(f'You must complete these first before you join.', target='output')

    # This will output the team based on the following sections.
    sections = document.getElementById('Section').value
    if sections == "Emerald":
        display(f'You are in Yellow Tigers.', target='output')
    elif sections == "Ruby":
        display(f'You are in Red bulldogs', target='output')
    elif sections == "Sapphire":
        display(f'You are in Blue Bears.', target='output')
    elif sections == "Topaz":
        display(f'You are in Green Hornets', target='output')