*** Settings ***
Library  Browser

*** Variables ***
${SERVER}     localhost:5001
${DELAY}      500ms
${HOME_URL}   http://${SERVER}
${NEW_PAPER_URL}  http://${SERVER}/new_paper
${NEW_BOOK_URL}  http://${SERVER}/new_book
${NEW_CONFERENCE_URL}  http://${SERVER}/new_conference
${PAPERS_URL}  http://${SERVER}/papers
${BOOKS_URL}  http://${SERVER}/books
${CONFERENCE_URL}  http://${SERVER}/conferences
${RESET_URL}  http://${SERVER}/reset_db
${BROWSER}    chromium
${HEADLESS}   false

*** Keywords ***
Open And Configure Browser
    IF  $HEADLESS == 'true'
        New Browser  browser=${BROWSER}  headless=True
    ELSE
        New Browser  browser=${BROWSER}  headless=False  slowMo=${DELAY}
    END
    New Context
    New Page  about:blank

New Reference Page Should Be Open
    Get Title  ==  Uusi viite

New Books Page Should Be Open
    Get Title  ==  Uusi kirja

New Conference Page Should Be Open
    Get Title  ==  Uusi konferenssi

Reset Database
    Go To  ${RESET_URL}

Check All Checkbox Should Check All Checkboxes
    Get Element Count    css=input[name="selected_references"]    >    0
    ${checkboxes}=    Get Elements    css=input[name="selected_references"]
    Check Checkbox    css=#select-all
    FOR    ${checkbox}    IN    @{checkboxes}
        Get Checkbox State    ${checkbox}    ==    checked
    END