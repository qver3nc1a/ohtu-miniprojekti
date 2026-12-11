*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser

*** Test Cases ***
Filter Dialog Opens
    Go To  ${HOME_URL}
    Click  css=button[id="filter-open"]
    Get Text    role=dialog[name="Suodatus"]    *=    Aakkos jarjestys

Empty Filter Should Return All References
    Go To  ${NEW_PAPER_URL}
    Fill Field  key  robot_filter_test
    Fill Field  author  Paper Smith
    Fill Field  title  Robot Filter Test Paper
    Fill Field  journal  Test Journal
    Fill Field  year  2020
    Click  css=button[value="paper"]

    Go To  ${NEW_BOOK_URL}
    Fill Field  key  robot_filter_test
    Fill Field  author  Book Smith
    Fill Field  title  Robot Filter Test Book
    Fill Field  year  2020
    Click  css=button[value="book"]
    
    Go To  ${HOME_URL}
    Click  css=button[id="filter-open"]
    
    Click  css=form button[form="filter-form"]

    Get Text  body  *=  Robot Filter Test Paper
    Get Text  body  *=  Robot Filter Test Book

Reference Should Be Found and filteredd With Search
    Go To  ${HOME_URL}
    Click  css=button[id="filter-open"]
    
    Fill Field  title  Robot Filter Test Paper
    Click  css=form button[form="filter-form"]

    Get Text  body  *=  Robot Filter Test Paper
    Get Text  body  !=  Robot Filter Test Book


Deselecting Book Doesnt Return Book
    Go To  ${HOME_URL}
    Click  css=button[id="filter-open"]
    
    Uncheck Checkbox  css=input[type="checkbox"][value="book"] 
    Click  css=form button[form="filter-form"]

    Get Text  body  *=  Robot Filter Test Paper
    Get Text  body  !=  Robot Filter Test Book

*** Keywords ***

Fill Field
    [Arguments]  ${field_name}  ${value}
    Fill Text  css=input[name="${field_name}"]  ${value}
