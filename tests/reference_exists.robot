*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
#Test Setup       Reset Database

*** Test Cases ***

Paper exists After Submission
    Go To  ${NEW_PAPER_URL}
    Fill Field  key  test
    Fill Field  author  John Smith
    Fill Field  title  Paper Title
    Fill Field  journal  Journal Name
    Fill Field  year   2020
    Fill Field  volume   2
    Fill Field  number   1
    Fill Field  pages   1-4
    Click  css=button[value="paper"]
    Go To  ${PAPERS_URL}
    Get Text  body  *=  John Smith

Book exists After Submission
    Go To  ${NEW_BOOK_URL}
    Fill Field  key  test
    Fill Field  author  Book Smith
    Fill Field  title  Paper Title
    Fill Field  publisher  Publisher Name
    Fill Field  address  Address Name
    Fill Field  year   2020
    Click  css=button[value="book"]
    Go To  ${BOOKS_URL}
    Get Text  body  *=  Book Smith

Conference exists After Submission
    Go To  ${NEW_CONFERENCE_URL}
    Fill Field  key  test
    Fill Field  author  Conference Smith
    Fill Field  title  Paper Title
    Fill Field  publisher  Publisher Name
    Fill Field  address  Address Name
    Fill Field  year   2020
    Click  css=button[value="conference"]
    Go To  ${CONFERENCE_URL}
    Get Text  body  *=  Conference Smith

Check All Checkbox Selects Every Reference
    Go To  ${NEW_PAPER_URL}
    Fill Field  key  check-all-paper
    Fill Field  author  Check All Author
    Fill Field  title  Check All Paper
    Fill Field  journal  Check All Journal
    Fill Field  year  2020
    Click  css=button[value="paper"]

    Go To  ${NEW_BOOK_URL}
    Fill Field  key  check-all-book
    Fill Field  author  Check All Author
    Fill Field  title  Check All Book
    Fill Field  publisher  Check All Publisher
    Fill Field  year  2020
    Click  css=button[value="book"]

    Go To  ${HOME_URL}/bibtex
    Check All Checkbox Should Check All Checkboxes

*** Keywords ***

Fill Field
    [Arguments]  ${field_name}  ${value}
    Fill Text  css=input[name="${field_name}"]  ${value}