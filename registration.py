from pyscript import display, document

def sign_in(e):
    document.getElementById('output').innerHTML = ' '

    UN = document.getElementById('user').value
    PW = document.getElementById('pass').value
    
    # This is how the registrations looks like.
    if len(UN) < 7:
        display("Your username should contain at least 7 characters.", target='output') # This will appear if you do less than 7 characters.
    elif len(PW) < 10:
        display("Your password should contain at least 10 characters.", target='output') # This will appear if you do less than 10 characters.
    elif PW.isalpha():
        display("Your password should include numbers.", target='output') # This will appear if you do not type numbers.
    elif PW.isdigit():
        display("Your password should include letters.", target='output') # This will appear if you do do not type letters.
    else:
        display("Wow! You're officially registered! Welcome!", target='output') # This will appear if you completed everything.